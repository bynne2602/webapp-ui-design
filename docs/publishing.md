# Đăng lên npm và PyPI

Sau khi đăng, người dùng cài bằng lệnh ngắn:

```bash
npx webapp-ui-design init --global                        # npm
pip install webapp-ui-design && uid install-skill --global  # PyPI
```

Tên `webapp-ui-design` còn trống trên cả npm và PyPI (kiểm ngày 30/11/2026). Ai đăng trước thì giữ tên.

Làm trên máy Windows, trong thư mục repo đã clone (`git clone https://github.com/bynne2602/webapp-ui-design`). Cần Node ≥ 18 và Python ≥ 3.10.

## npm

1. Tạo tài khoản ở https://www.npmjs.com/signup và bật xác thực 2 bước (npm bắt buộc khi đăng).
2. Đăng nhập trong terminal:
   ```powershell
   npm login
   ```
3. Kiểm gói rồi đăng:
   ```powershell
   npm publish --dry-run
   npm publish --access public
   ```
4. Thử: `npx webapp-ui-design --version` phải in `3.1.0`.

## PyPI

1. Tạo tài khoản ở https://pypi.org/account/register/, bật xác thực 2 bước, rồi tạo API token ở **Account settings → API tokens** (lần đầu chọn phạm vi "Entire account"; sau khi đăng xong nên tạo token mới chỉ cho project `webapp-ui-design`).
2. Cài công cụ và đóng gói (lệnh này chép skill, catalog, token vào gói rồi build):
   ```powershell
   python -m pip install --upgrade build twine
   python tools/build_pypi.py
   python -m twine check dist-pypi/*
   ```
3. Đăng. Khi được hỏi, username là `__token__`, password là API token (bắt đầu bằng `pypi-`):
   ```powershell
   python -m twine upload dist-pypi/*
   ```
4. Thử trong môi trường sạch:
   ```powershell
   python -m venv %TEMP%\uidtest
   %TEMP%\uidtest\Scripts\pip install webapp-ui-design
   %TEMP%\uidtest\Scripts\uid install-skill --global
   ```

Muốn thử trước mà không ảnh hưởng bản thật thì đăng lên https://test.pypi.org với `twine upload --repository testpypi dist-pypi/*`.

## Ra bản mới

1. Tăng `version` ở **cả** `package.json`, `pyproject.toml`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` (cùng một số, ví dụ 3.1.1) và ghi vào `CHANGELOG.md`.
2. Chạy kiểm: `uid validate --strict && pytest -q && uid sync-skill --check`.
3. Commit, push, rồi `npm publish` và `python tools/build_pypi.py && python -m twine upload dist-pypi/*`.

npm và PyPI không cho đăng lại cùng số phiên bản, kể cả khi đã xoá bản cũ.

## Không bao giờ
- Không commit token npm/PyPI vào repo. `.npmrc` và `.pypirc` chỉ để trong thư mục người dùng.
