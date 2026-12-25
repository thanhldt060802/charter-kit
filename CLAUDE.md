# charter-kit — quy ước làm việc với repo kit

File này dành cho agent làm việc **trên chính repo `charter-kit`**: viết luật, vai trò, mẫu, CLI.

Nó không phải điểm vào của các dự án dùng kit. Với các dự án đó, `charter agent claude` sinh `CLAUDE.md` riêng trong repo dự án.

## Đọc ở đầu phiên

1. [`DESIGN.md`](DESIGN.md): thiết kế đã duyệt. Đây là nguồn duy nhất cho nội dung kit.
2. [`README.md`](README.md): cách dùng, phải luôn khớp với DESIGN.
3. `CHANGELOG.md` và `backlog.md` của kit, nếu đã có.
4. `git log --oneline -10` để biết việc gần nhất.

## Lộ trình hiện tại

Bước 1, MVP (DESIGN mục 16). Viết theo thứ tự; chủ dự án duyệt **từng nhóm** xong mới sang nhóm sau:

1. `rules/` 00–11 (DESIGN mục 8);
2. `agents/`: 6 vai trò (DESIGN mục 6.4, 9);
3. `templates/`: khuôn cứng / khuôn mở (DESIGN mục 7, 7.11);
4. `AGENTS.md` mẫu + adapter Claude (DESIGN mục 14), CLI `bin/charter` (`init`, `agent`, `check`, `index`; DESIGN mục 12), `manifest.toml`, tag `v0.1.0`.

## Luật

- **Không tự thêm luật, tài liệu hay tính năng ngoài DESIGN.** Chỗ DESIGN mơ hồ hoặc cần đổi: gom thành câu hỏi cho chủ dự án. Khi được chốt thì sửa DESIGN (bảng đầu + dòng Lịch sử) trong cùng thay đổi, và cập nhật README nếu ảnh hưởng cách dùng.
- **Tối thiểu (N8):** chỉ làm phần thật sự cần; thêm luật khi có bằng chứng thiếu.
- **Không sửa repo của dự án nào** (ví dụ Plexo) từ phiên kit. Kit và dự án chỉ trao đổi qua góp ý (từ dự án sang kit) và tag version (từ kit về dự án).
- **Nội dung kit trung lập** (kit là repo public):
  - `rules/`, `agents/`, `templates/`, `bin/`, `manifest.toml` (phần dự án dùng): không chứa tên dự án, tên tài khoản, email, đường dẫn máy; ví dụ dùng `<org>`, `<user>`.
  - `DESIGN.md`, `CHANGELOG.md`, `backlog.md`: được nêu tên dự án thử nghiệm và dự án gửi góp ý, nhưng vẫn không chứa tài khoản, email, đường dẫn máy.
- **Git:** hỏi chủ dự án trước **mọi** commit; chủ dự án tự push. Trailer commit theo cấu hình của agent.
- **Báo cáo** cuối mỗi việc: đã làm gì, file nào, đã kiểm gì (link, mã luật, khớp DESIGN), còn câu hỏi gì.
- Xưng "tôi" / "bạn" với chủ dự án.
