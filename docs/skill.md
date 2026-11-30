# Lớp skill

`skill/` là **nguồn duy nhất**. Adapter sinh từ đây (`uid sync-skill`).

```
skill/
  SKILL.md            ≤150 dòng: facet, lệnh tra cứu, bảng chọn workflow, 9 luật, output contract
  workflows/*.md      15 quy trình
  references/*.md     8 cheatsheet đọc nhanh (không cần engine)
  prompts/*.md        prompt cho tool sinh ảnh / builder (v0, Lovable, Bolt)
  scripts/uid(.cmd)   wrapper gọi engine
```

## Ma trận workflow
| Workflow | Đầu vào | Lệnh engine chính | Đầu ra |
|---|---|---|---|
| discover-context | yêu cầu mơ hồ | `analyze repo`, `list industry` | 5 facet + giả định |
| generate-ui | 1 màn hình | `search`, `show`, `tokens export` | brief + code + checklist |
| generate-landing-page | sản phẩm | `show lay.landing-page` | landing đủ section |
| generate-dashboard | dữ liệu | `show lay.saas-dashboard` | KPI, chart, bảng, states |
| generate-app-flow | luồng | `show ptn.*` | sơ đồ màn hình + từng màn |
| analyze-interface | ảnh / URL | `analyze screenshot|url` | cấu trúc + entity |
| reference-to-code | ảnh mẫu | `refs-like`, `analyze` | code học cấu trúc, không chép brand |
| audit-ui | UI | `check *` | điểm 6 trục + lỗi có ID |
| redesign-ui | UI cũ | audit → `tokens generate` | trước/sau |
| build-design-system | brand | `tokens generate|export` | preset + export |
| adapt-platform | UI + đích | `show --platform` | bảng ánh xạ + code native |
| responsive-adapt | layout | `show --form-factor`, `check responsive` | breakpoint + code |
| motion-spec | tương tác | `search --kind motion`, `check motion` | bảng spec |
| accessibility-fix | lỗi a11y | `check ux|a11y|contrast` | diff + kiểm lại |
| handoff | thiết kế chốt | `show --json`, `tokens export` | gói bàn giao |

## 6 trục audit
Phân cấp thị giác · Quy ước nền tảng · Accessibility · Độ phủ states · Responsive · Motion & hiệu năng.
