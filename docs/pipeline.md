# Pipeline

Chi tiết lệnh: [`pipeline/README.md`](../pipeline/README.md).

```
collect → normalize → annotate (auto_tag + review_ui) → deduplicate → license gate → publish
```
Mỗi item trong `pipeline/inbox/<batch>/` là cặp `<tên>.png|webm` + `<tên>.json`. Mỗi bước đọc/ghi lại JSON, nên chạy lại được và dừng giữa chừng không mất dữ liệu.

- **publish** chỉ nhận item `review_status: reviewed`, `gate: ok|metadata-only`, không trùng.
- `metadata-only` (link-only, proprietary…) → ghi manifest **không** media.
- Sau publish: `uid validate && uid build`.

Đã chạy thử end-to-end bằng một batch giả (ảnh vẽ bằng Pillow, license own) trong lúc tạo repo — chưa chạy với trang web thật.
