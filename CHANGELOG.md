# Changelog

Thay đổi của charter-kit theo version, kèm nguồn góp ý và hướng dẫn migration (DESIGN mục 13).

## v0.1.2 — 2026-12-28

Patch: sửa hai lỗi của CLI và nới hai chỗ chủ dự án chốt (DESIGN Q17, Q18). Lỗi phát hiện khi chạy thử v0.1.1 trên bản sao của Plexo.

- Sửa lỗi: `check` báo hỏng link đúng khi đường dẫn mã hóa URL (`%20`, `%E1%BB%83`…); nay giải mã trước khi kiểm.
- Sửa lỗi: `init` / `index` ghi đè `README.md` viết tay ở chỗ mục lục (requirements, specs, task-phases). Nay dừng và báo, không ghi đè; `check` báo lỗi.
- Sửa lỗi (có từ v0.1.0): `check` dừng với lỗi khi một file đã track bị xóa khỏi thư mục mà chưa commit; nay bỏ qua file không còn trên đĩa.
- `[owners]` trong `charter.toml`: dự án khai báo thêm đường dẫn ngoài tài liệu cho vai trò, cộng vào quyền mặc định của kit (Q17). Không nhận đường dẫn chồng lên một `doc:`.
- `glossary.md`: ba cột đầu `Tiếng Việt | English | Mã` cố định, sau đó được thêm cột; được chia mục `##` theo nhóm (Q18).

Migration: không bắt buộc. Nâng version theo README §9. Nếu repo tài liệu có `README.md` viết tay ở chỗ mục lục, chuyển nội dung sang tài liệu khác trước khi chạy lại `init`. Có thư mục ngoài tài liệu thì khai báo `[owners]`.

Nguồn góp ý: chạy thử kit trên bản sao của Plexo; chủ dự án chốt Q17, Q18.

## v0.1.1 — 2026-12-27

Patch: chỉ đổi vị trí file mẫu, nội dung mẫu không đổi (DESIGN Q16).

- Cây `templates/` phản chiếu cây repo tài liệu của dự án: `docs/requirements/requirement.md`, `docs/specs/spec.md`, `access.md` và `access.local.md` ở gốc `templates/`, mẫu theo phase trong `task-phases/phase/`.
- `manifest.toml` trỏ tới vị trí mới.

Migration: không có. Dự án chỉ nâng version theo README §9 (checkout tag, sửa `kit_version` trong `charter.toml`, chạy lại `init`, `agent <tên>`, `check`).

Nguồn góp ý: chủ dự án xem lại kit sau v0.1.0.

## v0.1.0 — 2026-12-27

Bản MVP (DESIGN mục 16, bước 1).

- `rules/` 00–11: luật trung lập, mã mục `[XX-nx]`, 17 mã tài liệu `doc:`.
- `agents/`: 6 vai trò (`orchestrator` + 5 sub-agent), khai báo trung lập (mô tả, nhóm công cụ `read` / `search` / `edit` / `shell`).
- `templates/`: mẫu khuôn cứng (REQ, SPEC, phase, file mốc, checkpoint, `test.md`, `summary.md`, ghi chú phát hành, contract, mã lỗi, repo, thuật ngữ, quyết định, backlog, `access.md`, `access.local.md`), mẫu khuôn mở (kiến trúc, phát triển, triển khai, phát hành, vận hành), `AGENTS.md`.
- `adapters/claude/`: `CLAUDE.md`, sub-agent `.claude/agents/`, `.claude/settings.json` chặn ghi `.charter/`, khóa `env` trong `.claude/settings.local.json`.
- `manifest.toml`: mã tài liệu (đường dẫn mặc định, bắt buộc, khuôn, mẫu), mã mục rule, chủ sở hữu tài liệu theo vai trò.
- CLI `bin/charter`: `init`, `agent claude`, `check`, `index`.

Chưa có: `sync`, adapter `gemini` (bước 3). Việc để sau: `backlog.md`.

Nguồn góp ý: chưa có (bản đầu).
