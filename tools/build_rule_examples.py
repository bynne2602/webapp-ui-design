"""Dựng ảnh minh hoạ Đúng / Sai cho skill/rules/examples/.

Mọi nội dung là tự viết (tên, giá, chữ đều giả định cho ví dụ); không dùng ảnh hay logo của bên khác.
Chạy: python tools/build_rule_examples.py [--browser /đường/dẫn/chromium]
"""
from __future__ import annotations

import argparse
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "skill" / "rules" / "examples"

BASE_CSS = """
:root{--bg:#f6f7f9;--surface:#fff;--text:#1b1f24;--muted:#5b6470;--subtle:#8a929c;--border:#dde1e6;--strong:#8a929c;
--primary:#1f5fbf;--primary-hover:#194f9f;--on-primary:#fff;--danger:#b42318;--danger-bg:#fdecea;--success:#1a7f45;--success-bg:#e7f5ec;
--warning:#9a5b00;--focus:#1f5fbf;--r-sm:6px;--r-md:8px;--r-lg:14px;
--font:"Be Vietnam Pro","Inter","Noto Sans",system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;font-family:var(--font);color:var(--text);background:#e9ecf0;font-size:16px;line-height:1.5}
.wrap{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:24px;width:1200px}
.panel{background:var(--bg);border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:12px;min-height:360px}
.tag{font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;display:inline-flex;gap:6px;align-items:center}
.ok .tag{color:var(--success)}.bad .tag{color:var(--danger)}
.ok{outline:2px solid #b7dfc6}.bad{outline:2px solid #f3c1bb}
.note{font-size:14px;color:var(--muted);margin:0}
.stage{flex:1;display:flex;align-items:flex-start;justify-content:center}
.card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r-lg);padding:20px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:40px;padding:0 16px;border-radius:var(--r-md);font:600 15px/1 var(--font);border:1px solid transparent;white-space:nowrap}
.btn-primary{background:var(--primary);color:var(--on-primary)}
.btn-outline{background:var(--surface);color:var(--text);border-color:var(--strong)}
.btn-text{background:none;color:var(--primary);padding:0 8px}
label{font-weight:600;font-size:15px}
.input{height:44px;border:1px solid var(--strong);border-radius:var(--r-md);background:var(--surface);padding:0 12px;display:flex;align-items:center;font-size:16px}
.hint{font-size:14px;color:var(--muted)}
.err{font-size:14px;color:var(--danger);display:flex;gap:6px;align-items:flex-start}
table{border-collapse:collapse;width:100%;font-size:15px}th,td{padding:10px 12px;border-bottom:1px solid var(--border)}th{font-size:13px;color:var(--muted);font-weight:600}
.num{font-variant-numeric:tabular-nums;text-align:right}
"""

TICK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12l5 5 9-10"/></svg>'
CROSS = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M6 6l12 12M18 6L6 18"/></svg>'
ALERT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.5"/></svg>'


def page(ok_html, ok_note, bad_html, bad_note, extra_css=""):
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}{extra_css}</style></head><body>
<div class="wrap">
<section class="panel ok"><span class="tag">{TICK} Đúng</span><p class="note">{ok_note}</p><div class="stage">{ok_html}</div></section>
<section class="panel bad"><span class="tag">{CROSS} Sai</span><p class="note">{bad_note}</p><div class="stage">{bad_html}</div></section>
</div></body></html>"""


def field(lbl, val, gap_in, hint=None, err=None):
    h = f'<span class="hint">{hint}</span>' if hint else ""
    e = f'<span class="err">{ALERT}{err}</span>' if err else ""
    border = "border-color:var(--danger);border-width:2px;" if err else ""
    return f'<div style="display:flex;flex-direction:column;gap:{gap_in}px"><label>{lbl}</label>{h}<div class="input" style="{border}">{val}</div>{e}</div>'


EX = {}

# ---------- VIS ----------
EX["vis-proximity"] = page(
    f'<div class="card" style="width:420px;display:flex;flex-direction:column;gap:24px">{field("Họ và tên","Trần Gia Huy",6)}{field("Số điện thoại","0903 123 456",6)}{field("Email","huy.tran@congty.vn",6)}</div>',
    "Label cách ô của nó 6px, các cặp cách nhau 24px: nhìn là biết label thuộc ô nào (VIS-01).",
    '<div class="card" style="width:420px;display:flex;flex-direction:column;gap:14px"><label>Họ và tên</label><div class="input">Trần Gia Huy</div><label>Số điện thoại</label><div class="input">0903 123 456</div><label>Email</label><div class="input">huy.tran@congty.vn</div></div>',
    "Mọi thứ cách đều 14px: label nằm lơ lửng giữa hai ô.",
)

EX["vis-hierarchy"] = page(
    '<div class="card" style="width:440px"><div style="font-size:13px;color:var(--muted);font-weight:600">Đơn #DH-20481 · 28/11/2026</div><div style="font-size:28px;font-weight:700;line-height:1.25;margin:6px 0 4px">Đang giao hàng</div><div style="color:var(--muted);font-size:15px">Dự kiến nhận trước 18:00 hôm nay tại 12 Lý Tự Trọng, Q.1</div><div style="display:flex;gap:8px;margin-top:20px"><span class="btn btn-primary">Theo dõi đơn</span><span class="btn btn-text">Liên hệ shipper</span></div></div>',
    "Ba cấp rõ: trạng thái 28 đậm → chi tiết 15 xám → hành động. Nheo mắt vẫn thấy 'Đang giao hàng' (VIS-04).",
    '<div class="card" style="width:440px"><div style="font-size:17px;font-weight:700">Đơn #DH-20481 · 28/11/2026</div><div style="font-size:18px;font-weight:700;margin:6px 0 4px">Đang giao hàng</div><div style="font-size:16px;font-weight:700">Dự kiến nhận trước 18:00 hôm nay tại 12 Lý Tự Trọng, Q.1</div><div style="display:flex;gap:8px;margin-top:20px"><span class="btn btn-primary">Theo dõi đơn</span><span class="btn btn-primary">Liên hệ shipper</span></div></div>',
    "Ba dòng cùng đậm, cỡ chênh 1–2px, hai nút đặc: không có gì nổi lên.",
)

EX["vis-alignment"] = page(
    '<div class="card" style="width:460px;display:flex;flex-direction:column;gap:12px;align-items:flex-start"><div style="font-size:24px;font-weight:700;line-height:1.3">Lớp boxing 45 phút, tối đa 12 người</div><p style="margin:0;color:var(--muted)">3 phòng tập ở Q.1, Q.3, Thảo Điền. Buổi đầu miễn phí, mang theo giày thể thao.</p><ul style="margin:0;padding-left:20px;color:var(--text)"><li>Huấn luyện viên có chứng chỉ</li><li>Găng tay cho mượn</li></ul><span class="btn btn-primary">Đặt buổi thử</span></div>',
    "Tiêu đề, đoạn, danh sách, nút cùng một mép trái (VIS-06).",
    '<div class="card" style="width:460px;display:flex;flex-direction:column;gap:12px"><div style="font-size:24px;font-weight:700;line-height:1.3;text-align:center">Lớp boxing 45 phút, tối đa 12 người</div><p style="margin:0;color:var(--muted);text-align:center">3 phòng tập ở Q.1, Q.3, Thảo Điền. Buổi đầu miễn phí, mang theo giày thể thao.</p><ul style="margin:0 0 0 36px;padding-left:20px"><li>Huấn luyện viên có chứng chỉ</li><li>Găng tay cho mượn</li></ul><span class="btn btn-primary" style="align-self:flex-end">Đặt buổi thử</span></div>',
    "Căn giữa, thụt lề và căn phải trộn trong một khối: mắt phải nhảy ba đường căn.",
)

EX["vis-one-accent"] = page(
    '<div class="card" style="width:460px"><div style="font-size:22px;font-weight:700">Gói Doanh nghiệp</div><div style="color:var(--muted);margin:4px 0 16px">Tối đa 50 người dùng, hỗ trợ 24/7</div><div style="display:flex;gap:8px;flex-wrap:wrap"><span class="btn btn-primary">Đăng ký dùng thử</span><span class="btn btn-outline">So sánh gói</span><span class="btn btn-text">Liên hệ tư vấn</span></div></div>',
    "Một nút đặc, một nút viền, một nút chữ: rõ đâu là bước chính (VIS-05, CMP-07).",
    '<div class="card" style="width:460px"><div style="font-size:22px;font-weight:700">Gói Doanh nghiệp</div><div style="color:var(--muted);margin:4px 0 16px">Tối đa 50 người dùng, hỗ trợ 24/7</div><div style="display:flex;gap:8px;flex-wrap:wrap"><span class="btn btn-primary">Đăng ký dùng thử</span><span class="btn btn-primary" style="background:#7a3fd1">So sánh gói</span><span class="btn btn-primary" style="background:#d1336b">Liên hệ tư vấn</span></div></div>',
    "Ba nút đặc ba màu: người dùng không biết nên bấm cái nào.",
)

# ---------- TYP ----------
EX["typ-scale"] = page(
    '<div class="card" style="width:460px"><div style="font-size:30px;font-weight:700;line-height:1.2">Báo cáo tháng 11</div><div style="font-size:20px;font-weight:600;margin:16px 0 4px;line-height:1.35">Doanh thu theo kênh</div><p style="margin:0;font-size:16px;line-height:1.6">Kênh cửa hàng chiếm phần lớn doanh thu, kênh online tăng đều qua bốn tuần.</p><div style="font-size:13px;color:var(--muted);margin-top:8px">Cập nhật 30/11/2026 08:00</div></div>',
    "Bốn cỡ từ thang 13 · 16 · 20 · 30, line-height giảm khi cỡ tăng (TYP-01, TYP-02).",
    '<div class="card" style="width:460px"><div style="font-size:23px;font-weight:600;line-height:1.6">Báo cáo tháng 11</div><div style="font-size:19px;font-weight:600;margin:16px 0 4px;line-height:1.6">Doanh thu theo kênh</div><p style="margin:0;font-size:17px;line-height:1.2">Kênh cửa hàng chiếm phần lớn doanh thu, kênh online tăng đều qua bốn tuần.</p><div style="font-size:15px;color:var(--muted);margin-top:8px">Cập nhật 30/11/2026 08:00</div></div>',
    "Cỡ 15 · 17 · 19 · 23 gần nhau, tiêu đề line-height 1.6, body tiếng Việt 1.2: dấu chạm dòng.",
)

LONG = "Nước dùng được hầm từ xương ống trong mười hai tiếng, bánh phở tráng mỗi sáng tại bếp. Quán mở cửa từ sáu giờ sáng đến mười giờ tối, có chỗ đậu xe máy trước cửa và nhận đặt bàn cho nhóm từ tám người trở lên."
EX["typ-line-length"] = page(
    f'<p style="max-width:62ch;margin:0;line-height:1.6;font-size:16px">{LONG}</p>',
    "Khoảng 60–65 ký tự mỗi dòng, mắt dễ tìm đầu dòng tiếp (TYP-03).",
    f'<p style="margin:0;line-height:1.35;font-size:13px;width:100%">{LONG} {LONG}</p>',
    "Chữ nhỏ chạy hết bề ngang, ~110 ký tự/dòng, line-height thấp.",
)

EX["typ-vietnamese"] = page(
    '<div class="card" style="width:460px"><div style="font-size:34px;font-weight:700;line-height:1.25">Đặt lịch khám nhi</div><p style="margin:8px 0 0;line-height:1.6">Kết quả xét nghiệm trả trong ngày. Bác sĩ trực từ 7:00–20:00, kể cả Chủ nhật.</p><div style="margin-top:12px;font-size:20px;letter-spacing:.02em">ặ ẫ ỗ ữ ự ẳ — Ặ Ỗ Ữ Ẵ</div></div>',
    "Font có dấu thiết kế riêng, line-height đủ cho dấu chồng (TYP-05).",
    '<div class="card" style="width:460px"><div style="font-size:34px;font-weight:700;line-height:1;height:30px;overflow:hidden;display:flex;align-items:flex-end;text-transform:uppercase">Đặt lịch khám nhi</div><p style="margin:8px 0 0;line-height:1.15">Kết quả xét nghiệm trả trong ngày. Bác sĩ trực từ 7:00–20:00, kể cả Chủ nhật.</p><div style="margin-top:12px;font-size:20px">ặ ẫ ỗ ữ ự ẳ — Ặ Ỗ Ữ Ẵ</div></div>',
    "Chữ hoa trong khung cao cố định bị cắt dấu; body line-height 1.15.",
)

# ---------- COL ----------
EX["col-gradient-neon"] = page(
    '<div style="width:480px;background:#14171c;color:#e8eaee;border-radius:14px;padding:28px"><div style="font-size:13px;color:#9aa3ae;font-weight:600">Phần mềm quản lý kho</div><div style="font-size:28px;font-weight:700;line-height:1.25;margin:6px 0 10px">Biết hàng nào sắp hết trước khi khách hỏi</div><p style="margin:0 0 18px;color:#b9c0c9">Đồng bộ tồn kho giữa 3 chi nhánh mỗi 5 phút.</p><span class="btn" style="background:#8ab4f8;color:#0b1a33">Dùng thử 14 ngày</span></div>',
    "Nền xám rất tối, chữ ~90% sáng, nhấn xanh bão hoà vừa, không gradient, không glow (COL-05, COL-06, COL-07).",
    '<div style="width:480px;background:linear-gradient(135deg,#6a11cb,#2575fc 50%,#ff2fb3);color:#fff;border-radius:24px;padding:28px"><div style="font-size:13px;font-weight:600">✨ Phần mềm quản lý kho</div><div style="font-size:28px;font-weight:800;line-height:1.25;margin:6px 0 10px;background:linear-gradient(90deg,#a6ff00,#00f0ff);-webkit-background-clip:text;color:transparent">Nâng tầm quản lý kho của bạn</div><p style="margin:0 0 18px;color:#e0d7ff">Giải pháp toàn diện cho mọi doanh nghiệp.</p><span class="btn" style="background:#a6ff00;color:#111;box-shadow:0 0 24px #a6ff00,0 0 48px #a6ff0080">🚀 Bắt đầu ngay</span></div>',
    "Gradient đa hue, chữ gradient, nút lime phát sáng, emoji, khẩu hiệu rỗng: năm dấu hiệu 'chất AI'.",
)

EX["col-dark-mode"] = page(
    '<div style="width:460px;background:#16181d;border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:10px"><div style="background:#1f2228;border:1px solid #2c3038;border-radius:12px;padding:16px;color:#e6e8eb"><div style="font-weight:600">Số dư khả dụng</div><div style="font-size:26px;font-weight:700;font-variant-numeric:tabular-nums">12.480.000 ₫</div></div><div style="background:#262a31;border:1px solid #343944;border-radius:12px;padding:16px;color:#c9ced6">Lớp nổi cao hơn thì sáng hơn một bậc, không cần bóng.</div><span class="btn" style="background:#9ec1ff;color:#0a1b3a;align-self:flex-start">Chuyển tiền</span></div>',
    "Nền #16181d, surface sáng dần theo độ cao, nhấn tông 200 (COL-05).",
    '<div style="width:460px;background:#000;border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:10px"><div style="background:#000;box-shadow:0 8px 24px rgba(0,0,0,.6);border-radius:12px;padding:16px;color:#fff"><div style="font-weight:300">Số dư khả dụng</div><div style="font-size:26px;font-weight:300">12.480.000 ₫</div></div><div style="background:#000;border-radius:12px;padding:16px;color:#555">Bóng đen trên nền đen không tách được lớp.</div><span class="btn" style="background:#1f5fbf;color:#fff;align-self:flex-start">Chuyển tiền</span></div>',
    "Đen tuyền + trắng tinh + chữ mảnh 300, dùng bóng để tách lớp, chữ phụ #555 (2,6:1).",
)

EX["col-not-only-color"] = page(
    '<table><thead><tr><th style="text-align:left">Đơn</th><th style="text-align:left">Trạng thái</th></tr></thead><tbody>'
    '<tr><td>#DH-20481</td><td><span style="display:inline-flex;gap:6px;align-items:center;color:var(--success);background:var(--success-bg);padding:2px 10px;border-radius:999px;font-weight:600;font-size:14px">' + TICK + 'Đã giao</span></td></tr>'
    '<tr><td>#DH-20482</td><td><span style="display:inline-flex;gap:6px;align-items:center;color:var(--danger);background:var(--danger-bg);padding:2px 10px;border-radius:999px;font-weight:600;font-size:14px">' + ALERT + 'Giao thất bại</span></td></tr>'
    '<tr><td>#DH-20483</td><td><span style="display:inline-flex;gap:6px;align-items:center;color:var(--warning);background:#fff4e0;padding:2px 10px;border-radius:999px;font-weight:600;font-size:14px">' + ALERT + 'Chờ lấy hàng</span></td></tr></tbody></table>',
    "Màu + icon + chữ: người mù màu và screen reader đều hiểu (COL-09).",
    '<table><thead><tr><th style="text-align:left">Đơn</th><th style="text-align:left">Trạng thái</th></tr></thead><tbody>'
    '<tr><td>#DH-20481</td><td><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:#2e9d5b"></span></td></tr>'
    '<tr><td>#DH-20482</td><td><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:#d0453a"></span></td></tr>'
    '<tr><td>#DH-20483</td><td><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:#c9a227"></span></td></tr></tbody></table>',
    "Chỉ có chấm màu: đỏ và xanh lá trông giống nhau với người mù màu đỏ–lục.",
)

EX["col-60-30-10"] = page(
    '<div style="width:480px;background:#fff;border:1px solid var(--border);border-radius:14px;overflow:hidden"><div style="padding:12px 16px;border-bottom:1px solid var(--border);display:flex;justify-content:space-between;align-items:center"><b>Kho Minh Anh</b><span style="color:var(--muted);font-size:14px">Tồn kho · Đơn hàng · Báo cáo</span></div><div style="padding:16px;background:var(--bg)"><div class="card"><div style="font-weight:600">3 mặt hàng sắp hết</div><div style="color:var(--muted);font-size:14px;margin:4px 0 12px">Dưới mức tồn tối thiểu đã đặt</div><span class="btn btn-primary">Tạo đơn nhập</span></div></div></div>',
    "Trung tính chiếm gần hết, màu nhấn chỉ ở nút chính (~5%) (COL-01).",
    '<div style="width:480px;background:#1f5fbf;border-radius:14px;overflow:hidden;color:#fff"><div style="padding:12px 16px;background:#174a96;display:flex;justify-content:space-between;align-items:center"><b>Kho Minh Anh</b><span style="font-size:14px;color:#cfe0ff">Tồn kho · Đơn hàng · Báo cáo</span></div><div style="padding:16px"><div style="background:#2d6fd3;border:2px solid #8fb6f5;border-radius:14px;padding:20px"><div style="font-weight:600;color:#ffd84d">3 mặt hàng sắp hết</div><div style="font-size:14px;margin:4px 0 12px;color:#cfe0ff">Dưới mức tồn tối thiểu đã đặt</div><span class="btn" style="background:#ffd84d;color:#1b1f24">Tạo đơn nhập</span></div></div></div>',
    "Màu brand phủ toàn bộ, thêm vàng để 'nổi': không còn điểm nhấn.",
)

# ---------- GRD ----------
EX["grd-nested-radius"] = page(
    '<div style="width:320px;background:#fff;border:1px solid var(--border);border-radius:16px;padding:8px"><div style="height:160px;border-radius:8px;background:#cfd8e3"></div><div style="padding:10px 8px 6px"><b>Phòng Deluxe hướng phố</b><div style="color:var(--muted);font-size:14px">1.450.000 ₫ / đêm</div></div></div>',
    "Ngoài 16, padding 8 → trong 8: góc đồng tâm (GRD-04).",
    '<div style="width:320px;background:#fff;border:1px solid var(--border);border-radius:16px;padding:8px"><div style="height:160px;border-radius:16px;background:#cfd8e3"></div><div style="padding:10px 8px 6px"><b>Phòng Deluxe hướng phố</b><div style="color:var(--muted);font-size:14px">1.450.000 ₫ / đêm</div></div></div>',
    "Trong và ngoài cùng 16: góc trong trông phình ra.",
)

EX["grd-elevation"] = page(
    '<div style="display:flex;flex-direction:column;gap:16px;width:440px"><div class="card" style="box-shadow:0 1px 2px rgba(16,24,40,.06),0 1px 3px rgba(16,24,40,.08)">Cấp 1 · card trên nền</div><div class="card" style="box-shadow:0 4px 8px rgba(16,24,40,.06),0 12px 24px rgba(16,24,40,.08);width:70%">Cấp 3 · menu, popover</div></div>',
    "Bóng trung tính, hai lớp, độ mờ thấp, cấp càng cao càng xa (GRD-05).",
    '<div style="display:flex;flex-direction:column;gap:16px;width:440px"><div class="card" style="box-shadow:0 20px 50px rgba(122,63,209,.45);border-radius:28px">Card thường</div><div class="card" style="box-shadow:0 0 30px rgba(0,240,255,.8);border-radius:28px;width:70%">Menu</div></div>',
    "Bóng màu tím đậm cho card thường, glow cyan cho menu, bo 28 mọi thứ.",
)

EX["grd-spacing"] = page(
    '<div class="card" style="width:420px;padding:24px"><b style="font-size:18px">Địa chỉ giao hàng</b><div style="margin-top:8px;color:var(--muted)">12 Lý Tự Trọng, P. Bến Nghé, Q.1, TP.HCM</div><div style="margin-top:24px;display:flex;gap:8px"><span class="btn btn-outline">Sửa</span><span class="btn btn-text">Thêm địa chỉ</span></div></div>',
    "Khoảng cách 8 · 24 · 24 từ thang 4/8 (GRD-01).",
    '<div class="card" style="width:420px;padding:13px 27px 19px"><b style="font-size:18px">Địa chỉ giao hàng</b><div style="margin-top:3px;color:var(--muted)">12 Lý Tự Trọng, P. Bến Nghé, Q.1, TP.HCM</div><div style="margin-top:37px;display:flex;gap:5px"><span class="btn btn-outline">Sửa</span><span class="btn btn-text">Thêm địa chỉ</span></div></div>',
    "Padding 13/27/19, gap 3, 37, 5: mỗi chỗ một số, khối trông lệch.",
)

# ---------- CMP ----------
EX["cmp-form-errors"] = page(
    f'<div class="card" style="width:440px;display:flex;flex-direction:column;gap:20px">{field("Số điện thoại","0903 12",6,hint="Ví dụ: 0903 123 456",err="Nhập số điện thoại gồm 10 chữ số")}{field("Email (không bắt buộc)","",6)}<span class="btn btn-primary" style="align-self:flex-start">Gửi yêu cầu</span></div>',
    "Label luôn hiện, hint trên ô, lỗi dưới ô có icon + nói cách sửa, nút gửi vẫn bấm được (CMP-01, CNT-03).",
    '<div class="card" style="width:440px;display:flex;flex-direction:column;gap:20px"><div style="color:var(--danger);font-size:14px">Dữ liệu không hợp lệ!</div><div class="input" style="border-color:var(--danger);color:var(--text)">0903 12</div><div class="input" style="color:#b8bec6">Email *</div><span class="btn btn-primary" style="align-self:flex-start;opacity:.4">Gửi yêu cầu</span></div>',
    "Không label (placeholder thay label), lỗi chung chung ở đầu, chỉ viền đỏ, nút bị khoá không rõ vì sao.",
)

EX["cmp-empty-state"] = page(
    '<div class="card" style="width:440px;text-align:center;padding:36px 24px"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#8a929c" stroke-width="1.6"><path d="M6 3h9l3 3v15H6z"/><path d="M9 10h6M9 14h6M9 18h3"/></svg><div style="font-weight:700;font-size:18px;margin-top:8px">Chưa có hoá đơn nào</div><p class="note" style="margin:6px 0 16px">Hoá đơn bạn tạo hoặc nhập từ file Excel sẽ hiện ở đây.</p><div style="display:flex;gap:8px;justify-content:center"><span class="btn btn-primary">Tạo hoá đơn</span><span class="btn btn-outline">Nhập từ Excel</span></div></div>',
    "Nói khu vực này để làm gì + hành động bắt đầu (CMP-05).",
    '<div class="card" style="width:440px;text-align:center;padding:36px 24px;color:var(--subtle)">Không có dữ liệu</div>',
    "Chỉ 'Không có dữ liệu': người dùng không biết làm gì tiếp.",
)

EX["cmp-table-align"] = page(
    '<table><thead><tr><th style="text-align:left">Sản phẩm</th><th class="num">SL</th><th class="num">Doanh thu (₫)</th></tr></thead><tbody>'
    '<tr><td>Bàn gỗ sồi 1m2</td><td class="num">14</td><td class="num">48.300.000</td></tr>'
    '<tr><td>Ghế xoay lưới</td><td class="num">132</td><td class="num">171.600.000</td></tr>'
    '<tr><td>Kệ sách 5 tầng</td><td class="num">7</td><td class="num">9.450.000</td></tr></tbody></table>',
    "Chữ trái, số phải, tabular-nums, đơn vị ở tiêu đề cột (CMP-03, TYP-06).",
    '<table><thead><tr><th>Sản phẩm</th><th>SL</th><th>Doanh thu</th></tr></thead><tbody>'
    '<tr><td style="text-align:center">Bàn gỗ sồi 1m2</td><td style="text-align:center">14</td><td style="text-align:left">48300000đ</td></tr>'
    '<tr><td style="text-align:center">Ghế xoay lưới</td><td style="text-align:center">132</td><td style="text-align:left">171600000đ</td></tr>'
    '<tr><td style="text-align:center">Kệ sách 5 tầng</td><td style="text-align:center">7</td><td style="text-align:left">9450000đ</td></tr></tbody></table>',
    "Căn giữa mọi thứ, số căn trái không phân cách nghìn: không so sánh được.",
)

EX["ai-generic-vs-specific"] = page(
    '<div class="card" style="width:480px"><div style="font-size:13px;color:var(--muted);font-weight:600">Phòng khám Nhi Thu Hà · Q.3, TP.HCM (ví dụ)</div><div style="font-size:26px;font-weight:700;line-height:1.25;margin:6px 0 8px">Đặt lịch khám nhi, có kết quả trong ngày</div><p style="margin:0 0 14px;color:var(--muted)">Bác sĩ trực 7:00–20:00, kể cả Chủ nhật. Khám thường 250.000 ₫.</p><div style="display:flex;gap:8px"><span class="btn btn-primary">Chọn giờ khám</span><span class="btn btn-text">Gọi 028 1234 567</span></div></div>',
    "Nói rõ ai, làm gì, giờ nào, giá bao nhiêu (AI-07, CNT-04).",
    '<div class="card" style="width:480px;text-align:center"><div style="font-size:30px;line-height:1">🏥✨</div><div style="font-size:26px;font-weight:700;line-height:1.25;margin:6px 0 8px">Nâng tầm trải nghiệm chăm sóc sức khoẻ</div><p style="margin:0 0 14px;color:var(--muted)">Giải pháp toàn diện · 10.000+ khách hàng hài lòng · 99% đánh giá 5★</p><span class="btn btn-primary">Khám phá ngay</span></div>',
    "Emoji, khẩu hiệu rỗng, số liệu không nguồn, CTA mơ hồ (AI-05, AI-06, AI-07).",
)


# ---------- THM ----------
EX["thm-accent-shift"] = page(
    '<div style="display:flex;gap:12px"><div style="width:250px;background:#fff;border:1px solid #dcdcdc;border-radius:12px;padding:16px"><div style="font-weight:600;color:#232323">Gói Nhóm</div><div style="color:#6d6d6d;font-size:14px;margin:4px 0 12px">Tối đa 20 người</div><span class="btn" style="background:#285fbd;color:#fff">Dùng thử</span><div style="margin-top:10px"><a style="color:#285fbd">Xem chi tiết</a></div></div>'
    '<div style="width:250px;background:#141414;border:1px solid #303030;border-radius:12px;padding:16px"><div style="font-weight:600;color:#e8e8e8">Gói Nhóm</div><div style="color:#ababab;font-size:14px;margin:4px 0 12px">Tối đa 20 người</div><span class="btn" style="background:#74a4f6;color:#0f0f0f">Dùng thử</span><div style="margin-top:10px"><a style="color:#8ab8ff">Xem chi tiết</a></div></div></div>',
    "Cùng hue, bản tối sáng hơn và nhạt hơn; chữ trên nút đổi sang tối; link 9,1:1 (THM-05).",
    '<div style="display:flex;gap:12px"><div style="width:250px;background:#fff;border:1px solid #dcdcdc;border-radius:12px;padding:16px"><div style="font-weight:600;color:#232323">Gói Nhóm</div><div style="color:#6d6d6d;font-size:14px;margin:4px 0 12px">Tối đa 20 người</div><span class="btn" style="background:#285fbd;color:#fff">Dùng thử</span><div style="margin-top:10px"><a style="color:#285fbd">Xem chi tiết</a></div></div>'
    '<div style="width:250px;background:#141414;border:1px solid #303030;border-radius:12px;padding:16px"><div style="font-weight:600;color:#e8e8e8">Gói Nhóm</div><div style="color:#666;font-size:14px;margin:4px 0 12px">Tối đa 20 người</div><span class="btn" style="background:#285fbd;color:#fff">Dùng thử</span><div style="margin-top:10px"><a style="color:#285fbd">Xem chi tiết</a></div></div></div>',
    "Giữ nguyên màu của theme sáng: link 3,0:1, chữ phụ #666 chỉ 3,2:1 trên nền tối.",
)

EX["thm-surfaces"] = page(
    '<div style="width:520px;background:#141414;border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:10px;color:#e8e8e8"><div style="background:#1c1c1c;border-radius:12px;padding:14px">Mặt (surface) · L 0.225<div style="color:#ababab;font-size:14px">Chữ phụ 7,4:1 trên mặt</div></div><div style="background:#262626;border-radius:12px;padding:14px;margin-left:24px">Lớp nổi (raised) · L 0.26<div style="color:#ababab;font-size:14px">Chữ phụ vẫn 6,6:1</div></div><div style="background:#303030;border-radius:12px;padding:14px;margin-left:48px">Menu, popover (overlay) · L 0.29</div></div>',
    "Lớp càng cao càng sáng một bậc; chữ phụ kiểm trên từng lớp (THM-04, THM-06).",
    '<div style="width:520px;background:#141414;border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:10px;color:#e8e8e8"><div style="background:#141414;box-shadow:0 6px 18px rgba(0,0,0,.5);border-radius:12px;padding:14px">Card chỉ có bóng<div style="color:#707070;font-size:14px">Chữ phụ 3,7:1</div></div><div style="background:#141414;box-shadow:0 6px 18px rgba(0,0,0,.5);border-radius:12px;padding:14px;margin-left:24px">Lớp nổi trông như nền<div style="color:#5e5e5e;font-size:14px">Chữ phụ 2,8:1</div></div></div>',
    "Mọi lớp cùng màu nền, bóng đen không thấy; chữ phụ không đạt 4,5:1.",
)

# ---------- RSP ----------
EX["rsp-table-reflow"] = page(
    '<div style="width:300px;border:8px solid #1b1b1f;border-radius:28px;padding:12px;background:#fff;display:flex;flex-direction:column;gap:8px">'
    + ''.join('<div class="card" style="padding:12px"><div style="display:flex;justify-content:space-between"><b>#DH-2048%d</b><span style="color:var(--muted);font-size:14px">%s</span></div><div style="display:flex;justify-content:space-between;font-size:14px;margin-top:6px"><span style="color:var(--muted)">Tổng</span><b style="font-variant-numeric:tabular-nums">%s ₫</b></div></div>' % (i, d, t) for i, d, t in ((1, "28/11", "1.250.000"), (2, "28/11", "480.000"), (3, "27/11", "2.900.000")))
    + '</div>',
    "Phone: mỗi dòng thành thẻ nhãn–giá trị, chữ giữ 14–16px (RSP-05).",
    '<div style="width:300px;border:8px solid #1b1b1f;border-radius:28px;padding:12px;background:#fff;overflow:hidden"><table style="font-size:9px;width:420px"><thead><tr><th>Mã đơn</th><th>Ngày</th><th>Khách</th><th>Kênh</th><th>Trạng thái</th><th>Tổng</th></tr></thead><tbody>'
    + ''.join('<tr><td>#DH-2048%d</td><td>28/11</td><td>Nguyễn Văn A</td><td>Web</td><td>Đã giao</td><td>1.250.000 ₫</td></tr>' % i for i in (1, 2, 3))
    + '</tbody></table></div>',
    "Thu nhỏ nguyên bảng desktop: chữ 9px, tràn ngang, cột cuối bị cắt.",
)

EX["rsp-phone-nav"] = page(
    '<div style="width:300px;height:420px;border:8px solid #1b1b1f;border-radius:28px;background:#fff;display:flex;flex-direction:column;overflow:hidden"><div style="display:flex;justify-content:space-between;align-items:center;padding:12px 14px;border-bottom:1px solid var(--border)"><b>Bếp Nhà Sen</b><span class="btn btn-primary" style="height:36px">Đặt bàn</span></div><div style="flex:1;padding:14px;color:var(--muted);font-size:14px">Nội dung trang…</div><div style="display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--border);padding:6px 0 14px;font-size:12px;text-align:center"><div style="color:var(--primary);font-weight:600">Trang chủ</div><div>Thực đơn</div><div>Đơn hàng</div><div>Tài khoản</div></div></div>',
    "Phone: 4 mục chính ở thanh dưới có nhãn, chừa vùng an toàn; 1 nút chính trên cùng (RSP-05, RSP-07).",
    '<div style="width:300px;height:420px;border:8px solid #1b1b1f;border-radius:28px;background:#fff;overflow:hidden"><div style="display:flex;gap:6px;align-items:center;padding:8px;border-bottom:1px solid var(--border);font-size:9px;white-space:nowrap;overflow:hidden"><b style="font-size:11px">Bếp Nhà Sen</b><span>Trang chủ</span><span>Thực đơn</span><span>Chi nhánh</span><span>Câu chuyện</span><span>Tuyển dụng</span><span>Liên hệ</span><span class="btn btn-primary" style="height:20px;font-size:9px;padding:0 6px">Đặt bàn</span></div><div style="padding:14px;color:var(--muted);font-size:14px">Nội dung trang…</div></div>',
    "Giữ menu desktop trên phone: chữ 9px, vùng chạm 20px, mục cuối bị cắt.",
)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--browser", default="")
    ap.add_argument("--only", default="")
    a = ap.parse_args(argv)
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = OUT / "_src"
    tmp.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(**({"executable_path": a.browser} if a.browser else {}))
        pg = b.new_page(viewport={"width": 1248, "height": 600}, device_scale_factor=1)
        for name, doc in EX.items():
            if a.only and a.only not in name:
                continue
            f = tmp / f"{name}.html"
            f.write_text(doc, encoding="utf-8")
            pg.goto(f.as_uri())
            pg.wait_for_timeout(150)
            pg.locator(".wrap").screenshot(path=str(OUT / f"{name}.png"))
            print("ok", name)
        b.close()
    # chuyển sang webp nếu có Pillow, giữ dung lượng nhỏ
    try:
        from PIL import Image
        for p in OUT.glob("*.png"):
            Image.open(p).save(p.with_suffix(".webp"), "WEBP", quality=82, method=6)
            p.unlink()
    except ImportError:
        pass
    for f in tmp.glob("*.html"):
        f.unlink()
    tmp.rmdir()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
