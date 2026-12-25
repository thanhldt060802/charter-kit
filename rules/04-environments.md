# 04 — Môi trường (`EN`)

Tài liệu: `doc:development`, `doc:deployment`.

## EN-1. Các môi trường

- **[EN-1a]** Dự án có các môi trường local / dev / prod (hoặc tập khác khai báo trong `doc:deployment`). Được làm gì trên từng môi trường theo `doc:access` [AS-1].
- **[EN-1b]** Cách chạy local, công cụ dev: theo `doc:development`. Hạ tầng, CI/CD, tên secret: theo `doc:deployment`.

## EN-2. Đổi cấu hình

- **[EN-2a]** Mọi thay đổi cấu hình / hạ tầng đi qua script trung tâm (khóa `central_script` trong `charter.toml`, mô tả trong `doc:deployment`). Khi đổi cấu hình, kiểm và cập nhật script trung tâm trong cùng thay đổi.
- **[EN-2b]** Đổi cách chạy local thì cập nhật `doc:development`; đổi hạ tầng / triển khai thì cập nhật `doc:deployment`, trong cùng thay đổi.

## EN-3. Thao tác server

- **[EN-3a]** Mỗi thay đổi phải nói rõ có cần thao tác trên server không (ví dụ kéo code và chạy script trung tâm). Ghi ở mục *Ảnh hưởng server* của PR [GP-5a] và dòng **Server** của báo cáo [RT-1b].

## EN-4. Phiên bản đang chạy

- **[EN-4a]** `doc:deployment` khai báo cách xác nhận phiên bản đang chạy trên từng môi trường (endpoint trả phiên bản, tag image, thời điểm khởi động…). Dùng cách này trước khi kiểm trên dev [WF-3d].
