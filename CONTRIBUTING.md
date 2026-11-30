# Đóng góp

Cảm ơn bạn! Repo nhận 4 loại đóng góp: **nội dung** (entity, token, reference), **engine**, **skill/adapter**, **docs/eval**.

## Chuẩn bị
```bash
pip install -e ".[dev,image]"
pre-commit install
make check        # validate --strict + pytest + sync-check + eval
```

## Nội dung
1. `uid search` để tránh trùng → `uid new <kind> <slug>` → điền `TODO`. Hướng dẫn: `docs/contributing-content.md`.
2. Tự viết. Guideline nền tảng: tóm tắt + link. Không dán ảnh/văn bản có bản quyền.
3. Reference: qua `pipeline/` hoặc issue “Gửi reference”; license phải rõ.
4. Câu hỏi tìm không ra → issue “Tìm không ra” (thành case eval).

## Engine
- Test cho mọi thay đổi hành vi (`tests/unit|data|integration`).
- Đổi schema → bump `SCHEMA_VERSION` trong `engine/ui_intel/__init__.py`, ghi `schemas/CHANGELOG.md`.
- Không thêm phụ thuộc bắt buộc nặng; dùng extras (`image`, `browser`, `embed`).

## Skill
Chỉ sửa `skill/` và `adapters/templates/`, rồi `uid sync-skill`. `SKILL.md` ≤ 150 dòng.

## Quản trị
- Maintainer xem `.github/CODEOWNERS`. PR nội dung cần 1 review của người (không tính review do AI).
- Entity lên `reviewed`/`stable` theo tiêu chí ở `docs/contributing-content.md`.
- Ghi vào `CHANGELOG.md` đúng mục (engine / schema / dataset / skill).
