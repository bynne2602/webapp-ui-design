# Lưu trữ media reference

Media (ảnh/video) **không nằm trong git**. `references/media/` bị gitignore; manifest `.jsonl` chỉ giữ metadata + `sha256`.

## Quy ước đường dẫn

```
<gốc>/<sha256[0:2]>/<sha256>.<ext>        # vd: 3f/3fa9…e1.webp
```

`media[].uri` trong manifest = `sha256/<sha[0:2]>/<sha>.<ext>` (tương đối so với gốc storage).

## Kéo media về

```bash
UID_MEDIA_BASE=https://media.example.com/uid uid media pull            # tất cả
uid media pull --collection saas-landing --from /path/to/media-mirror   # một bộ, từ thư mục
```

`uid media pull` kiểm tra lại sha256 sau khi tải; sai là bỏ.

## Cấu hình R2 / S3 (cho maintainer)

| Biến | Ý nghĩa |
|---|---|
| `UID_MEDIA_BASE` | URL công khai (đọc) của bucket, vd `https://pub-xxxx.r2.dev/uid` |
| `UID_S3_ENDPOINT` | endpoint S3-compatible (R2: `https://<account>.r2.cloudflarestorage.com`) |
| `UID_S3_BUCKET` | tên bucket |
| `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` | khóa ghi (chỉ trong CI secret, **không commit**) |

`pipeline/publish/publish.py` upload các file chưa có trên bucket rồi ghi manifest.

## Quy tắc license

- Chỉ media có `source.redistributable: true` (license `own`, `CC-BY-4.0`, `CC0-1.0`, `MIT`) được lên bucket public.
- `link-only` / `proprietary` / `fair-use-internal`: manifest **không có** `media` (validator chặn). Bản nội bộ dùng bucket riêng.

## Trạng thái hiện tại (2026-11-28)

18 ảnh tự chụp từ demo tự viết (`ref-000001`…`ref-000018`) đi kèm repo trên máy maintainer tại `references/media/`. Chưa có bucket public — `UID_MEDIA_BASE` chưa được cấu hình.
