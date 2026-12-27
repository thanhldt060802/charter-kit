# 03 — Yêu cầu và spec (`RS`)

Tài liệu: `doc:requirements`, `doc:specs`, `doc:prototypes`, `doc:contracts`, `doc:glossary`.

Cấu trúc bảng đầu, các mục thân của từng loại: theo mẫu trong `.charter/templates/`. Luật chung về tài liệu duyệt: [DC].

## RS-1. Nhận yêu cầu

- **[RS-1a]** `orchestrator` chuyển **nguyên văn** lời chủ dự án cho `spec-writer` ghi REQ. Mục *Nguyên văn* không bao giờ sửa.
- **[RS-1b]** Yêu cầu mơ hồ: `spec-writer` soạn câu hỏi, `orchestrator` hỏi chủ dự án. Không đoán.
- **[RS-1c]** Yêu cầu mới mâu thuẫn spec hiện hành: `spec-writer` nêu mâu thuẫn kèm phương án, chủ dự án quyết, rồi mới sửa spec.

## RS-2. REQ mới hay Bổ sung

- **[RS-2a]**

  | Loại yêu cầu | Xử lý |
  |---|---|
  | Đứng riêng được, không cần REQ cũ để hiểu | REQ mới |
  | Thay đổi / làm rõ một điểm của REQ cũ | Không tạo REQ mới: thêm mục **Bổ sung `<ngày>`** (nguyên văn) vào REQ cũ; ý cũ bị đổi trong *Đối chiếu* đánh dấu *Đổi theo Bổ sung `<ngày>`*, ý mới thêm dòng; REQ về `Đang phân tích`; thêm dòng Lịch sử |
  | Mở rộng lớn dựa trên REQ cũ | REQ mới, ghi *Liên quan: REQ-x* |

  Tiêu chí nhanh: bỏ REQ cũ đi mà vẫn hiểu được → REQ mới; chỉ có nghĩa khi đặt cạnh REQ cũ → Bổ sung.
- **[RS-2b]** Yêu cầu đến khi phase đang chạy vẫn đi qua `spec-writer` trước, rồi `planner` đề xuất: thêm vào phase hiện tại (duyệt lại phase), sửa mốc chưa làm, hay để phase sau / Backlog.

## RS-3. Trạng thái và đối chiếu REQ

- **[RS-3a]** Trạng thái REQ: `Đang phân tích` → `Đã tách spec` → `Đã phủ đủ` → `Hoàn thành`; hoặc `Hủy` / `Trùng với REQ-x`.
  - `Đã phủ đủ`: mọi ý đã có spec phủ.
  - `Hoàn thành`: mọi spec của REQ đã `Hiện hành` và các phase làm chúng đã `Hoàn thành`; chuyển lúc tổng kết phase [RS-5f].
- **[RS-3b]** Bảng *Đối chiếu* ghi từng ý trong yêu cầu → spec / mục → trạng thái; sửa tại chỗ.
- **[RS-3c]** Yêu cầu nhỏ chỉ ra một spec: REQ chỉ gồm bảng đầu + *Nguyên văn*, bỏ *Đối chiếu*.
- **[RS-3d]** REQ không ghi tay danh sách phase; `charter index` suy ra REQ → SPEC → phase.

## RS-4. Hủy yêu cầu

- **[RS-4a]**

  | Tình huống | Xử lý |
  |---|---|
  | Hủy cả REQ, chưa làm gì | REQ → `Hủy` kèm lý do; SPEC liên quan chưa triển khai → `Hủy`; `planner` bỏ mốc liên quan (duyệt lại phase) |
  | Hủy một ý | Dòng đó trong *Đối chiếu* → `Bỏ` kèm lý do |
  | Hủy phần đã làm | Là yêu cầu gỡ tính năng: Bổ sung hoặc REQ mới "Gỡ …" → SPEC `Ngừng dùng` → `planner` thêm mốc gỡ code → kiểm thử như thường; không để code thừa |
  | Tạo nhầm / trùng | `Hủy` hoặc `Trùng với REQ-x`, kèm một dòng lý do |

## RS-5. Spec

- **[RS-5a]** Một REQ tách thành một hay nhiều SPEC. **Tạo** SPEC luôn xuất phát từ REQ hoặc Backlog, trước phase. **Cập nhật** SPEC trong phase chỉ qua định tuyến của `orchestrator` [WF-6].
- **[RS-5b]** Trạng thái: `Nháp` → `Chờ duyệt` → `Đã duyệt` → `Hiện hành` (đã lên dev; đặt lúc tổng kết phase [RS-5f]) → `Ngừng dùng` (kèm spec thay thế). `spec-writer` không tự chuyển sang `Đã duyệt`.
- **[RS-5c]** Mục *Luồng* chỉ ghi **tên** endpoint / event kèm link tới contract; chi tiết ở `doc:contracts`.
- **[RS-5d]** Spec có giao diện được kèm prototype (tùy chọn) trong `doc:prototypes`, thư mục `SPEC-<NNNN>-<slug>/`; duyệt cùng spec.
- **[RS-5e]** Thuật ngữ mới xuất hiện trong spec được thêm vào `doc:glossary` (vi / en / mã) trong cùng thay đổi.
- **[RS-5f]** Lúc tổng kết phase, `planner` liệt kê trong `summary.md` các SPEC cần chuyển `Hiện hành` và REQ cần chuyển `Hoàn thành`; `orchestrator` định tuyến; `spec-writer` chuyển trạng thái. Không chuyển theo từng mốc.

## RS-6. Contract

- **[RS-6a]** `<service>.md` trong `doc:contracts` là nơi **duy nhất** định nghĩa chi tiết endpoint / event: request, response, trường, mã lỗi. Mã lỗi dùng chung ở `errors.md`.
- **[RS-6b]** Mỗi endpoint / event có cột **Dùng ở** liệt kê các SPEC dùng nó. Trước khi sửa một endpoint / event, đọc cột này để biết luồng nào bị ảnh hưởng và cần kiểm lại.
- **[RS-6c]** Vòng đời:
  1. SPEC có mục *Contract đề xuất*, chỉ ghi phần thêm / đổi; duyệt cùng spec;
  2. mốc triển khai xong: `implementer` chuyển phần đó vào `<service>.md`; mục trong SPEC rút lại thành danh sách tên kèm link;
  3. SPEC sau sửa API cũ: ghi phần đổi trong *Contract đề xuất*; triển khai xong thì cập nhật contract của service.
