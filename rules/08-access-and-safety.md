# 08 — Quyền và an toàn (`AS`)

Tài liệu: `doc:access` (`access.md`, có commit) và `access.local.md` (gitignore).

## AS-1. Ma trận quyền

- **[AS-1a]** `doc:access` là ma trận **môi trường × hành động**; mỗi ô là *Được* / *Phải hỏi* / *Cấm*. Làm đúng theo ô tương ứng.
- **[AS-1b]** Hành động không có trong ma trận thì mặc định *Phải hỏi*.
- **[AS-1c]** Dữ liệu của môi trường dùng chung (dev…) chỉ đọc; thay đổi chỉ qua luồng app / API, trừ khi `doc:access` ghi khác.

## AS-2. Secret

- **[AS-2a]** Không có secret trong file có commit. Giá trị bí mật (mật khẩu, key, token, tài khoản test) chỉ nằm ở `*.local.md`, và `*.local.md` phải có trong `.gitignore`.
- **[AS-2b]** `doc:access` chỉ ghi host, tài khoản dùng cho việc gì, file secret ở đâu; không ghi giá trị. Tên secret (không giá trị) ghi ở `doc:deployment`.

## AS-3. Hành động phải hỏi

- **[AS-3a]** Ô *Phải hỏi*: hỏi chủ dự án, chờ trả lời rõ rồi mới làm. Ô *Cấm*: không làm.
- **[AS-3b]** `doc:access`, `access.local.md`, `charter.toml` do chủ dự án làm chủ; agent chỉ đề xuất nội dung sửa.

## AS-4. Dừng ngay

- **[AS-4a]** **Dừng mọi việc** và báo chủ dự án ngay khi lộ secret, hoặc khi thao tác trên prod thuộc một trong ba trường hợp:
  1. ô *Cấm* trong `doc:access`;
  2. ô *Phải hỏi* mà chủ dự án chưa đồng ý;
  3. phát hiện mình đang chạm nhầm prod (ví dụ cấu hình trỏ sai).

## AS-5. Kit chỉ đọc

- **[AS-5a]** `.charter/` (và repo `charter-kit`) **cấm ghi** với mọi vai trò trong dự án, kể cả khi thấy luật sai: ghi góp ý theo [WF-12]. `reviewer` trả lại mọi diff chạm `.charter/`; `charter check` kiểm `.charter/` sạch và khớp tag.

## AS-6. Tài khoản GitHub của agent

- **[AS-6a]** Chế độ tài khoản khai báo trong khối `[agent]` của `charter.toml`: `mode` (`personal` | `charter`) và `remote` (remote agent dùng để push). `doc:access` ghi chế độ đang dùng và quyền của tài khoản agent; đường dẫn, tên tài khoản phụ thuộc máy ở `access.local.md`.
- **[AS-6b]** Biến môi trường của agent (`GH_CONFIG_DIR`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`) lấy từ khối `env` trong `access.local.md`, do `charter agent` ghi vào cấu hình local của agent. Không đặt `GH_TOKEN` / `GITHUB_TOKEN` chung trong shell.
- **[AS-6c]** Agent chỉ push lên nhánh làm việc theo [GP-1] (`phase-<NN>/…`, `req-<NNNN>-<slug>`) qua `agent.remote`; không push nhánh nền, không merge. Lệnh `gh` cho repo code luôn ghi `-R <org>/<repo>`.

## AS-7. Kiểm định danh

- **[AS-7a]** `orchestrator` chạy ở đầu mỗi phiên và so với tài khoản khai báo trong `access.local.md`:

  ```bash
  gh api user --jq .login   # tài khoản gh thật sự dùng (không dựa vào gh auth status hay "lệnh chạy được")
  ssh -T <host-alias>       # khóa SSH của remote agent.remote
  git var GIT_AUTHOR_IDENT  # tên / email commit của agent
  ```

  Sai ở bất kỳ dòng nào thì dừng và báo chủ dự án.

## AS-8. Thiếu quyền hoặc thông tin

- **[AS-8a]** Thiếu quyền, secret hoặc thông tin về server: không đoán; về `orchestrator` để hỏi chủ dự án.
