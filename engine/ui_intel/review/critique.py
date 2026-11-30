"""uid critique — gộp đo máy (polish, responsive, target, luật UX, lỗi JS) + rubric thị giác thành
báo cáo có điểm và danh sách sửa ưu tiên. Agent đọc báo cáo, MỞ ẢNH trong thư mục render, sửa, rồi chạy lại.

Điểm máy chỉ bắt lỗi đo được. Phần "Agent tự nhìn" (rubric 8 câu) là bắt buộc để chấm thẩm mỹ.
"""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from ..validate.polish import evaluate, grade

VISUAL_RUBRIC = [
    ("Tiêu điểm 3 giây", "Nhìn ảnh desktop 3 giây: mắt rơi vào đâu đầu tiên? Có đúng thứ quan trọng nhất (tiêu đề/CTA/KPI chính) không?"),
    ("Một hành động chính", "Mỗi vùng chỉ một nút nổi bật nhất; các nút khác lùi về secondary/ghost?"),
    ("Nhịp khoảng trắng", "Khoảng cách trong nhóm < giữa các nhóm < giữa các section? Có chỗ chật hoặc hổng bất thường?"),
    ("Thẳng hàng", "Kẻ thước dọc ở mép trái nội dung: tiêu đề, đoạn văn, card, nút có cùng mép không?"),
    ("Tiết chế màu", "Ngoài màu trung tính chỉ 1 màu nhấn (+ màu trạng thái)? Màu nhấn dùng cho thứ quan trọng?"),
    ("Phân cấp chữ", "Phân biệt rõ 3 cấp: tiêu đề / nội dung / phụ — bằng cỡ + độ đậm + màu, không chỉ một yếu tố?"),
    ("Chi tiết hoàn thiện", "Icon cùng nét/cỡ, viền mảnh đồng nhất, bóng nhẹ cùng hướng, số liệu canh phải tabular, không chữ bị cắt?"),
    ("Mobile là thiết kế riêng", "Ảnh phone: điều hướng đúng kiểu (tab bar/sheet), chạm ≥ 44px, không chỉ là desktop bị bóp nhỏ?"),
]

WEIGHTS = {"polish": 45, "ux": 20, "responsive": 15, "targets": 10, "runtime": 10}


def critique(target: str, out: Path, sizes=("phone", "desktop"), themes=("light", "dark"), static_html: str | None = None) -> dict:
    from ..validate.target_size import check as targets
    from ..validate.ux_rules import check_html
    from .render import render
    r = render(target, out, sizes=sizes, themes=themes)
    # 1) polish theo từng viewport
    pol = {}
    for size, m in r["metrics"].items():
        s, iss, stats = evaluate(m)
        pol[size] = {"score": s, "grade": grade(s), "issues": [asdict(i) for i in iss], "stats": stats}
    polish_score = min(v["score"] for v in pol.values()) if pol else 0
    # 2) luật UX tĩnh
    if static_html is None:
        from ..analyze.dom import fetch
        try:
            static_html, _ = fetch(target)
        except Exception:
            static_html = ""
    ux = [x.__dict__ for x in check_html(static_html)] if static_html else []
    ux_pen = sum(25 if x["severity"] == "critical" else 12 if x["severity"] == "major" else 4 for x in ux)
    ux_score = max(0, 100 - ux_pen)
    # 3) responsive (từ ảnh đã chụp)
    over = [s for s in r["shots"] if s["overflow"]]
    resp_score = 100 - 50 * len({s["size"] for s in over})
    # 4) vùng chạm (phone)
    small = targets(target, 24)
    tgt_score = max(0, 100 - 10 * len(small))
    # 5) lỗi JS
    rt_score = 0 if r["js_errors"] else 100
    parts = {"polish": polish_score, "ux": ux_score, "responsive": max(resp_score, 0), "targets": tgt_score, "runtime": rt_score}
    total = round(sum(parts[k] * w for k, w in WEIGHTS.items()) / sum(WEIGHTS.values()))
    fixes = []
    for x in ux:
        fixes.append((0 if x["severity"] == "critical" else 1, f"[{x['severity']}] {x['entity']}: {x['message']}"))
    for size, v in pol.items():
        for i in v["issues"]:
            fixes.append((1 if i["severity"] == "major" else 2, f"[{i['severity']}] polish/{i['rule']} ({size}): {i['message']} → {i['fix']}"
                                                                 + (f" · vd: {'; '.join(map(str, i['examples'][:2]))}" if i["examples"] else "")))
    for s in over:
        fixes.append((0, f"[critical] tràn ngang ở {s['size']}/{s['theme']} ({s['scrollWidth']}px > {s['vw']}px) → `uid check responsive` để tìm phần tử"))
    for s in small[:5]:
        fixes.append((1, f"[major] vùng chạm {s['w']}x{s['h']} < 24px: <{s['tag']}> “{s['text']}”"))
    for e in r["js_errors"][:3]:
        fixes.append((0, f"[critical] lỗi JS: {e}"))
    seen, ordered = set(), []
    for _, f in sorted(fixes, key=lambda x: x[0]):
        if f not in seen:
            seen.add(f); ordered.append(f)
    passed = total >= 85 and not any(f.startswith(("[critical]", "[major]")) for f in ordered)
    report = {"target": target, "score": total, "grade": grade(total), "pass": passed, "parts": parts, "fixes": ordered,
              "shots": [str(out / s["file"]) for s in r["shots"]], "polish": pol, "ux": ux, "small_targets": small,
              "visual_rubric": [{"name": n, "question": q} for n, q in VISUAL_RUBRIC]}
    (out / "critique.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "critique.md").write_text(to_markdown(report), encoding="utf-8")
    return report


def to_markdown(rep: dict) -> str:
    L = [f"# Critique — {rep['target']}", "",
         f"**Điểm máy: {rep['score']}/100 ({rep['grade']}) — {'ĐẠT' if rep['pass'] else 'CHƯA ĐẠT'}** "
         "(đạt = ≥ 85 và không còn lỗi critical/major)", "",
         "| Phần | Điểm |", "|---|---|", *[f"| {k} | {v} |" for k, v in rep["parts"].items()], "",
         f"## Sửa theo thứ tự ({len(rep['fixes'])})", *([f"{i}. {f}" for i, f in enumerate(rep["fixes"], 1)] or ["_không có_"]), "",
         "## Agent tự nhìn (bắt buộc)", "Mở từng ảnh dưới đây và trả lời 8 câu; câu nào “không” → thêm vào danh sách sửa:", "",
         *[f"- `{s}`" for s in rep["shots"]], "",
         *[f"{i}. **{r['name']}** — {r['question']}" for i, r in enumerate(rep["visual_rubric"], 1)], "",
         "Sửa xong chạy lại `uid critique` (tối đa 2–3 vòng). Ghi điểm trước/sau vào Checklist của output."]
    return "\n".join(L) + "\n"
