# 05 — Phát hành (`RL`)

Tài liệu: `doc:release`, `doc:releases`.

## RL-1. Quy trình phát hành

- **[RL-1a]** Phát hành theo `doc:release`: cách đánh phiên bản, thứ tự deploy, migration dữ liệu, rollback. `doc:release` do `planner` làm chủ.
- **[RL-1b]** Thay đổi chạm nhiều repo có phụ thuộc: merge và deploy theo thứ tự thư viện dùng chung → service → tài liệu [GP-2a].
- **[RL-1c]** Deploy lên môi trường nào, ai được làm: theo `doc:access` [AS-1]. Thao tác trên prod thuộc các trường hợp ở [AS-4a]: dừng và báo.

## RL-2. Ghi chú phát hành

- **[RL-2a]** Ghi chú phát hành `<version>.md` trong `doc:releases` là tài liệu duyệt, tùy chọn: tạo từ lần phát hành đầu tiên, mỗi lần phát hành một file. Chủ là `planner`.
