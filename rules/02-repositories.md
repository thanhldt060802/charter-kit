# 02 — Repo (`RP`)

Tài liệu: `doc:repositories`, `charter.toml`.

## RP-1. Vị trí repo và thư mục làm việc

- **[RP-1a]** Dự án có một repo tài liệu gốc, nơi gắn kit ở `.charter/`. Kit không gắn vào repo code.
- **[RP-1b]** Mọi repo code clone vào `src/` của repo tài liệu, theo danh sách `[[repos]]` trong `charter.toml`. `src/` nằm trong `.gitignore`; mỗi repo code là git repo riêng, remote riêng, nhánh riêng.
- **[RP-1c]** Agent luôn làm việc từ gốc repo tài liệu. Không mở phiên thẳng trong một repo code, vì ở đó agent không có luật. Lệnh git cho repo code chạy bằng `git -C src/<repo> …`.

## RP-2. Tạo repo mới

- **[RP-2a]** Repo mới cần đủ: dòng `[[repos]]` trong `charter.toml` (agent đề xuất, chủ dự án sửa [AS-3b]), `doc:repositories` `<repo>.md`, CI, quy ước code. Tạo repo trên GitHub là hành động *phải hỏi* nếu `doc:access` không ghi khác [AS-1b].

## RP-3. Quy ước code

- **[RP-3a]** Quy ước code của một repo ghi trong `<repo>.md` thuộc `doc:repositories`; code mới theo đúng quy ước đó.
- **[RP-3b]** `<repo>.md` ghi cấu trúc, bảng dữ liệu, cấu hình, biến môi trường, quy ước code; **không** ghi API (API ở `doc:contracts` [RS-6]).
