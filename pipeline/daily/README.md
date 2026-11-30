# Bổ sung dataset hằng ngày

Mỗi sáng 5:00 máy nghiên cứu (Windows) tự chạy `run_daily.ps1` → `daily_update.py`:

1. `git pull`, chọn site thật mới từ Tranco top 300.000, trộn ngẫu nhiên theo ngày (bỏ site và thương hiệu đã có, bỏ hạ tầng/CDN, người lớn, cờ bạc), khoảng 25% site Việt Nam.
2. Chụp theo lô 40 site bằng `pipeline/collect/component_capture.py` (tôn trọng robots.txt) tới khi **mỗi loại trong 26 loại có ≥ 20 mẫu khác nhau mới**, tối đa 700 site hoặc 5 giờ. Loại nào chưa đủ thì ghi rõ trong báo cáo, không độn mẫu.
3. Gộp với dữ liệu cũ, dựng lại `docs/dataset/components/` và `skill/rules/18-component-library.md`; ghi `pipeline/sites/daily/<ngày>.csv` và `docs/dataset/daily/<ngày>.md`.
4. Tăng patch version (package.json, pyproject.toml, plugin), ghi CHANGELOG, chạy `uid validate --strict`, `pytest -q`, `uid sync-skill --check`. Lỗi thì không đẩy.
5. Commit, tag `v<phiên bản>`, push `main`. Lần chạy lỗi trước để lại file dở thì được cất vào `git stash`, không xoá. Nếu máy có token thì đăng PyPI (`twine`) và npm.

Ảnh cắt và jsonl thô nằm ở `D:\webapp-ui-design\dataset-capture\daily\<ngày>\` (không phát hành). Kết quả lần chạy gần nhất: `daily\last-run.json`, log: `daily\log-<ngày>.txt`.

## Cài một lần
```powershell
powershell -ExecutionPolicy Bypass -File pipeline\daily\setup_daily.ps1
```
Chạy ngay không chờ lịch: `Start-ScheduledTask -TaskName webapp-ui-design-daily-dataset`.

## Đăng PyPI/npm tự động
Token chỉ để trên máy, không đưa vào repo hay chat:
- PyPI: tạo API token cho project `webapp-ui-design`, lưu vào `%USERPROFILE%\.pypirc` (`[pypi]` `username = __token__`, `password = pypi-…`).
- npm: tạo Granular Access Token có quyền publish và bật "bypass 2FA", rồi `npm config set //registry.npmjs.org/:_authToken <token>` (ghi vào `%USERPROFILE%\.npmrc`).
Thiếu token thì bước đăng được bỏ qua và ghi vào `last-run.json`; GitHub vẫn được push.
