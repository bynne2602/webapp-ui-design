# ADR 0002 — ID ổn định có prefix và resolve theo facet

**Trạng thái:** chấp nhận · 2026-11-28

## Quyết định
- ID `<prefix>.<slug>` (12 prefix), không đổi sau phát hành; thay thế bằng `deprecated` + `replaced_by`.
- Một entity cho mọi nền tảng; khác biệt nằm ở `form_factor_overrides`, `platform_overrides` (lồng `form_factors`), và `industry_constraints` của entity ngành.
- Thứ tự: base → form factor → platform → platform×form factor → industry.

## Lý do
Tránh nhân bản `tab-bar-ios`, `tab-bar-android`… vốn trôi lệch nhau. Agent hỏi đúng ngữ cảnh và nhận đúng một bản đã gộp, kèm `resolved.applied` để giải thích.

## Hệ quả
Merge list theo khoá (nối `notes/checklist/must_follow…`, thay thế list khác) phải được ghi rõ và test (`tests/unit/test_resolver.py`).
