# Pipeline reference

Luồng đưa ảnh/video UI vào `references/` có kiểm soát license và trùng lặp.

```
collect → normalize → annotate → deduplicate → license gate → publish
pipeline/inbox/<batch>/  (ảnh + capture.json)      → references/manifests/*.jsonl + references/media/
```

| Bước | Lệnh | Trạng thái |
|---|---|---|
| collect web | `python pipeline/collect/web_capture.py <url> --batch b1 --license own` | chạy được (cần `pip install playwright`) |
| collect states | `python pipeline/collect/state_capture.py <url> --states states.yaml --batch b1` | chạy được (Playwright) |
| collect motion | `python pipeline/collect/motion_capture.py <url> --batch b1` | chạy được — quay video webm, **chưa** tách keyframe |
| collect device | `pipeline/collect/device_capture.md` | hướng dẫn thủ công (simulator/emulator) |
| import Figma | `python pipeline/collect/import_figma.py <file-key> --node <id>` | **stub**: cần `FIGMA_TOKEN`; chỉ dùng file bạn sở hữu |
| normalize | `python pipeline/normalize/normalize.py pipeline/inbox/b1` | chạy được (Pillow): webp, sha256, dHash |
| annotate | `python pipeline/annotate/auto_tag.py pipeline/inbox/b1` | heuristic: palette, theme, gợi ý entity từ DOM; **không** có vision model |
| review | `python pipeline/annotate/review_ui.py pipeline/inbox/b1` | duyệt trên terminal; quy tắc ở `annotate/guidelines.md` |
| dedupe | `python pipeline/deduplicate/dedupe.py pipeline/inbox/b1` | dHash Hamming ≤ 6 so với batch + manifest |
| license | `python pipeline/license/gate.py pipeline/inbox/b1` | chặn `unknown`; media chỉ giữ khi license cho phép |
| publish | `python pipeline/publish/publish.py pipeline/inbox/b1 --manifest web` | cấp `ref-NNNNNN`, ghi manifest, chép media |

## Luật thu thập
1. Tôn trọng `robots.txt` và Điều khoản dịch vụ; `web_capture.py` kiểm robots trước khi chụp và dừng nếu bị cấm.
2. Không đăng nhập, không vượt paywall, không chụp dữ liệu cá nhân.
3. Ảnh của bên thứ ba: mặc định `link-only` (chỉ metadata + URL); không đưa media vào bản public.
4. Guideline của Apple/Google/Microsoft: chỉ link + tóm tắt bằng lời mình.
