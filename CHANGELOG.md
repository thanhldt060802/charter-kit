# Changelog

Thay đổi của charter-kit theo version, kèm nguồn góp ý và hướng dẫn migration (DESIGN mục 13).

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
