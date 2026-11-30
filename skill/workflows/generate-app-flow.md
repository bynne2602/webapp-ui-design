# Workflow: generate-app-flow — nhiều màn hình, navigation map, transition

**Input:** user journey · **Engine:** `ptn.*`, `mot.*`, `plt.*` · **Output:** sơ đồ màn hình + transition + code từng màn

## Bước

1. Viết journey thành các bước người dùng (động từ): “mở app → đăng nhập → xem số dư → chuyển tiền → xác nhận → biên nhận”.
2. Map mỗi bước vào `ptn.*`: `uid search "<bước>" --kind pattern --platform P`. Ví dụ: `ptn.authentication`, `ptn.onboarding`, `ptn.checkout`, `ptn.permission-request`.
3. **Navigation map** (mermaid) theo mô hình điều hướng của `plt.<platform>`:
   ```mermaid
   graph LR
     Tab1[Trang chủ] --> Detail[Chi tiết giao dịch]
     Tab2[Chuyển tiền] -->|push| Confirm[Xác nhận] -->|push| Receipt[Biên nhận]
     Confirm -.->|sheet| Bio[Sinh trắc]
   ```
   Ghi rõ: tab gốc, push, modal/sheet, deep link.
4. **Transition** cho từng cạnh: push → `mot.screen-push`; list → detail → `mot.shared-element`; sheet → `mot.sheet-present`. Mỗi cái có fallback reduced motion.
5. **Non-happy path cho từng màn:** loading, empty, error, offline, không quyền, phiên hết hạn. Hành động không đảo ngược (tiền) → xác nhận; còn lại ưu tiên `ptn.undo`.
6. Code từng màn theo `generate-ui.md`; dùng chung token + component.
7. Checklist theo flow: back/gesture đúng, giữ trạng thái khi quay lại, deep link mở đúng màn.
