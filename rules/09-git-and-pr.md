# 09 — Git và PR (`GP`)

Tài liệu: `charter.toml` (nhánh nền từng repo, `[agent]`).

## GP-1. Nhánh

- **[GP-1a]** Nhánh của mốc: `phase-<NN>/m<k>-<slug>`, tạo từ nhánh nền của từng repo (`base_branch` trong `charter.toml`). Nhánh tự xóa sau khi merge (GitHub: *Automatically delete head branches*).
- **[GP-1b]** Repo tài liệu cũng đi theo nhánh + PR như repo code.

## GP-2. Mốc đụng nhiều repo

- **[GP-2a]** Mỗi repo một PR, cùng tên nhánh; các PR link chéo nhau; mô tả ghi thứ tự merge nếu có phụ thuộc (thư viện dùng chung trước, service sau, tài liệu cuối).

## GP-3. PR xếp chồng

- **[GP-3a]** Mốc sau cần code của mốc trước mà PR trước chưa merge: nhánh mốc sau tạo từ nhánh mốc trước; mô tả PR ghi *"merge sau PR của M<k>"*. PR trước phải sửa theo góp ý thì `implementer` cập nhật nhánh mốc sau theo.

## GP-4. Commit

- **[GP-4a]** Thông điệp có mã mốc và vai trò: `PH-<NN>/M<k> [<vai-trò>]: …`; viết theo ngôn ngữ dự án (`language` trong `charter.toml`); trailer theo cấu hình của agent.
- **[GP-4b]** Mỗi commit chỉ đổi file thuộc quyền của vai trò ghi trong commit [WF-10a]; `charter check` đối chiếu.

## GP-5. PR

- **[GP-5a]** Mô tả PR gồm: Mốc · Làm gì · Đối chiếu DoD / SPEC · Kết quả review · Kiểm thử đã chạy (tầng 1) · Tài liệu đã cập nhật · Vấn đề ISS liên quan · **Ảnh hưởng server** [EN-3a].
- **[GP-5b]** `orchestrator` mở PR sau khi review sạch; chủ dự án approve và merge. Agent không bao giờ tự merge.

## GP-6. Sửa lỗi sau merge

- **[GP-6a]** Nhánh mới `phase-<NN>/m<k>-fix-<slug>` (hoặc mốc mới do `planner` thêm [WF-9a]); PR ghi mã ISS.
