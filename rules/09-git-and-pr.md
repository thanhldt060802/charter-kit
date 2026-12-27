# 09 — Git và PR (`GP`)

Tài liệu: `charter.toml` (nhánh nền từng repo, `[agent]`).

## GP-1. Nhánh

- **[GP-1a]** Nhánh của mốc: `phase-<NN>/m<k>-<slug>`, tạo từ nhánh nền của từng repo (`base_branch` trong `charter.toml`). Nhánh tự xóa sau khi merge (GitHub: *Automatically delete head branches*).
- **[GP-1b]** Repo tài liệu cũng đi theo nhánh + PR:

  | Việc | Nhánh | Commit |
  |---|---|---|
  | Yêu cầu mới (REQ, SPEC) | `req-<NNNN>-<slug>` | `REQ-<NNNN> [spec-writer]: …` |
  | Kế hoạch phase | `phase-<NN>/plan` | `PH-<NN> [planner]: …` |
  | Mốc (file mốc, checkpoint, tài liệu kỹ thuật) | `phase-<NN>/m<k>-<slug>` [GP-1a] | `PH-<NN>/M<k> [<vai-trò>]: …` |
  | ISS dẫn tới sửa REQ / SPEC / kế hoạch giữa phase | `phase-<NN>/iss-<k>` | `ISS-<NN>-<k> [<vai-trò>]: …` |
  | Ghi chép sau merge của cả phase: `Đã merge` (`implementer`), *Kiểm trên dev* + `Đã kiểm trên dev` (`tester`), dòng / trạng thái *Vấn đề* (`orchestrator`) | `phase-<NN>/dev` [GP-1c] | `PH-<NN>/M<k> [<vai-trò>]: …` |
  | Đóng phase: `test.md` + `summary.md` + chuyển SPEC `Hiện hành` / REQ `Hoàn thành` | `phase-<NN>/close` | `PH-<NN> [<vai-trò>]: …` |
- **[GP-1c]** Nguyên tắc: chỉ tách nhánh riêng khi nội dung cần chủ dự án duyệt hoặc phải merge cùng code; phần ghi chép thì gộp.
  - `phase-<NN>/dev`: các đợt kiểm cộng dồn vào một PR mở sẵn; chủ dự án merge lúc tiện. Merge rồi thì đợt sau tạo lại nhánh cùng tên.
  - `orchestrator` commit dòng *Vấn đề* trên cùng nhánh với bằng chứng (cùng file).
  - Giữa hai lần merge PR `dev`, nhánh nền có thể chưa có `Đã kiểm trên dev`; khi xét điều kiện sang bước 7 [WF-1b], `orchestrator` đọc nhánh `phase-<NN>/dev`.
  - Bản sửa không nằm trên `dev`: sửa tài liệu cần duyệt đi `phase-<NN>/iss-<k>`, sửa code đi `phase-<NN>/m<k>-fix-<slug>` [GP-6a]. Kết quả kiểm lại và trạng thái ISS ghi lại trên `dev`.
  - Trạng thái phase trong `phase.md` đổi trên nhánh của bước gây ra nó: `Đang làm` (phase được duyệt) trên `phase-<NN>/plan`, cùng lúc điền ô *Duyệt*; `Kiểm thử` (bắt đầu bước 7) và `Hoàn thành` (tổng kết được duyệt) trên `phase-<NN>/close`; về `Đang làm` vì thêm mốc mới sau tầng 3 [WF-9a] trên `phase-<NN>/iss-<k>` của ISS dẫn tới mốc đó.

## GP-2. Mốc đụng nhiều repo

- **[GP-2a]** Mỗi repo một PR, cùng tên nhánh; các PR link chéo nhau; mô tả ghi thứ tự merge nếu có phụ thuộc (thư viện dùng chung trước, service sau, tài liệu cuối).

## GP-3. PR xếp chồng

- **[GP-3a]** Mốc sau cần code của mốc trước mà PR trước chưa merge: nhánh mốc sau tạo từ nhánh mốc trước; mô tả PR ghi *"merge sau PR của M<k>"*. PR trước phải sửa theo góp ý thì `implementer` cập nhật nhánh mốc sau theo.

## GP-4. Commit

- **[GP-4a]** Thông điệp có mã và vai trò: `PH-<NN>/M<k> [<vai-trò>]: …` (mốc), các dạng khác theo [GP-1b]; viết theo ngôn ngữ dự án (`language` trong `charter.toml`); trailer theo cấu hình của agent.
- **[GP-4b]** Mỗi commit chỉ đổi file thuộc quyền của vai trò ghi trong commit [WF-10a], kể cả đường dẫn dự án khai báo thêm trong `[owners]` của `charter.toml`; `charter check` đối chiếu.
- **[GP-4c]** Ai commit:
  - vai trò có công cụ `shell` tự commit phần của mình: `implementer` (repo code, và phần của mình trong repo tài liệu trên nhánh của mốc), `reviewer` và `tester` (phần của mình trong repo tài liệu);
  - `orchestrator` commit hộ `spec-writer` và `planner` (hai vai trò không có `shell`) ở repo tài liệu, mỗi commit ghi đúng tag vai trò; cộng phần của chính nó.
- **[GP-4d]** Vai trò commit nhánh nào thì push nhánh đó, qua `agent.remote` [AS-6c].

## GP-5. PR

- **[GP-5a]** Mô tả PR gồm: Mốc · Làm gì · Đối chiếu DoD / SPEC · Kết quả review · Kiểm thử đã chạy (tầng 1) · Tài liệu đã cập nhật · Vấn đề ISS liên quan · **Ảnh hưởng server** [EN-3a].
- **[GP-5b]** Chỉ `orchestrator` mở PR, ở mọi repo; PR của mốc mở sau khi review sạch. Chỉ chủ dự án approve và merge. Agent không bao giờ tự merge.
- **[GP-5c]** Tài liệu duyệt ở repo tài liệu: chủ dự án duyệt nội dung trong chat → vai trò chủ điền ô *Duyệt* [DC-4c] → `orchestrator` mở PR → chủ dự án merge (thủ tục).

## GP-6. Sửa lỗi sau merge

- **[GP-6a]** Nhánh mới `phase-<NN>/m<k>-fix-<slug>` (hoặc mốc mới do `planner` thêm [WF-9a]); PR ghi mã ISS.
