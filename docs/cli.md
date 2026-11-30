# CLI `uid`

Mặc định in text gọn cho agent; thêm `--json` (ở bất kỳ vị trí nào) để parse. Facet: `--platform --form-factor --industry --style --surface --input-mode`.

| Lệnh | Việc | Ví dụ |
|---|---|---|
| `build [--vector] [--export-tokens]` | compile catalog, FTS, graph; tuỳ chọn vector + ghi lại `tokens/exports/default` | `uid build --vector` |
| `validate [--strict] [-q]` | schema, taxonomy, link, token, license, orphan, mục thân | `uid validate --strict` |
| `search <q> [--kind] [--limit] [--no-semantic]` | tìm lai | `uid search "bảng giá" --kind pattern` |
| `show <id…> [--full]` | entity đã resolve theo facet | `uid show cmp.sheet --platform ios` |
| `related <id> [--depth] [--refs] [--tokens]` | đi theo graph | `uid related ptn.checkout --depth 2` |
| `refs <id> [--platform] [--all]` | reference minh hoạ | `uid refs lay.landing-page` |
| `refs-like <ảnh>` | reference giống ảnh (dHash) | `uid refs-like shot.png` |
| `list <kind> [--status]` | liệt kê | `uid list anti-pattern` |
| `analyze repo|url|html|screenshot|motion <target>` | phân tích | `uid analyze repo .` |
| `brief --purpose … [--prompt image|builder]` | design brief / prompt cho generator | `uid brief --purpose "onboarding" --platform android` |
| `tokens list|get|export|generate` | token | xem [tokens.md](tokens.md) |
| `check contrast [ảnh] [--preset]` | contrast token hoặc ảnh | `uid check contrast --preset glass` |
| `check ux <html>` | luật tĩnh → `anti.*` (exit 1 nếu có lỗi critical/major) | `uid check ux index.html` |
| `check motion <css|dir>` | animate thuộc tính layout, thiếu reduced-motion | `uid check motion src/` |
| `check responsive|a11y|target-size <url|html>` | Playwright (exit 2 nếu chưa cài) | `uid check responsive page.html --viewports 390x844,1280x800` |
| `check polish <url|html>` | độ chỉn chu đo trên trang đã render: số cỡ chữ, lưới 4px, số màu/radius, contrast thật của từng chữ, căn mép trái, font mặc định | `uid check polish index.html` |
| `render <url|html> [--sizes] [--themes] [--viewport-only]` | chụp ảnh phone/tablet/desktop × light/dark/high-contrast để **nhìn** kết quả | `uid render index.html --sizes phone,desktop --themes light,dark` |
| `critique <url|html> [--out]` | render + polish + luật UX + tràn ngang + vùng chạm + lỗi JS → điểm /100, danh sách sửa theo thứ tự, rubric 8 câu để tự nhìn. Đạt = ≥ 85 và không còn lỗi critical/major | `uid critique index.html --out /tmp/crit` |
| `media pull [--collection] [--from]` | tải media reference về `references/media/` | `uid media pull --collection saas-landing --from ./mirror` |
| `new <kind> <slug> [--subdir]` | scaffold entity | `uid new component chip --subdir inputs` |
| `sync-skill [--check]` | sinh adapter | `uid sync-skill --check` |
| `stats` | ma trận độ phủ kind × platform | |
| `version` | engine + schema + dataset version | |

## Mã thoát
`0` ok · `1` có lỗi kiểm tra · `2` thiếu phụ thuộc / tham số sai.

## Biến môi trường
| Biến | Ý nghĩa |
|---|---|
| `UID_HOME` | gốc repo (mặc định: đi ngược tìm `taxonomy/kinds.yaml`) |
| `UID_DIST` | thư mục build (mặc định `<home>/dist`) |
| `UID_MEDIA`, `UID_MEDIA_BASE` | thư mục / URL media reference |
| `UID_EMBED_MODEL` | model sentence-transformers cho `build --vector` |
| `UID_CHROMIUM` | đường dẫn Chromium cho check trình duyệt |

## Bỏ qua một luật có chủ đích
Trang trưng bày (ví dụ gallery của kit) có thể cố ý vi phạm một luật, như nhiều nút primary cạnh nhau. Gắn `data-uid-ignore="multiple-primary-cta"` (nhiều luật cách nhau bằng dấu cách) lên phần tử bất kỳ; `check ux` và `critique` bỏ các phát hiện của luật đó. Không dùng cho trang sản phẩm thật.
