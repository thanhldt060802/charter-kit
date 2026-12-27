# Quyền truy cập

<!-- Chủ dự án làm chủ; agent chỉ đề xuất [AS-3b]. Có commit: không ghi giá trị bí mật, giá trị ở access.local.md.
     Vai trò nào được sửa đường dẫn ngoài tài liệu (ví dụ infrastructure/, scripts/): dự án tự khai báo ở [owners] trong charter.toml [GP-4b]. -->

## Ma trận quyền

<!-- Mỗi ô: Được / Phải hỏi / Cấm. Hành động không có trong ma trận thì mặc định Phải hỏi [AS-1]. -->

| Hành động | local | dev | prod |
|---|---|---|---|
| Đọc DB | Được | Được | Cấm |
| Ghi / xóa DB trực tiếp | Được | Cấm (qua app / API) | Cấm |
| SSH server | — | Được, chỉ đọc | Cấm |
| Dừng / khởi động container | Được | Phải hỏi | Cấm |
| Deploy | — | Qua CI/CD (merge PR) | Phải hỏi |

## Tài khoản agent

<!-- Chế độ (personal | charter), quyền của tài khoản agent, không được merge [AS-6a]. -->

## Host và tài khoản

<!-- Host, tài khoản dùng cho việc gì, file secret ở đâu; không ghi giá trị. -->
