# 01 — Kiến trúc (`AR`)

Tài liệu: `doc:architecture`.

## AR-1. Đọc trước khi sửa

- **[AR-1a]** Thay đổi chạm nhiều service / thành phần: đọc `doc:architecture` trước khi lập kế hoạch hay viết code.

## AR-2. Đổi kiến trúc

- **[AR-2a]** Đổi thành phần hệ thống, cách các thành phần giao tiếp, xác thực / phân quyền, nơi lưu dữ liệu hoặc quy ước chung toàn hệ thống là đổi kiến trúc: phải qua checkpoint đã duyệt [WF-11a] trước khi code.
- **[AR-2b]** Phương án đã chốt được `implementer` ghi vào `doc:architecture` trong cùng thay đổi; lý do ghi một dòng trong `doc:decisions` [WF-11b].
