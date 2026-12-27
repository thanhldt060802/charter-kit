# 10 — Tài liệu (`DC`)

Áp dụng cho mọi tài liệu dự án. Cấu trúc cụ thể từng loại: mẫu trong `.charter/templates/`.

## DC-1. Loại tài liệu

- **[DC-1a]**

  | Loại | Gồm | Đặc điểm |
  |---|---|---|
  | **Duyệt** | REQ, SPEC, phase, checkpoint, `summary.md`, ghi chú phát hành | Ghi một việc cụ thể, đi qua các trạng thái, chủ dự án duyệt. Có bảng đầu + mục *Lịch sử* |
  | **Sống** | `doc:architecture`, `doc:repositories`, `doc:contracts`, `doc:development`, `doc:deployment`, `doc:release`, `doc:operations`, `doc:glossary`, `doc:backlog`, `doc:decisions`, `doc:access` | Không có trạng thái; chỉ chứa **nội dung đã chốt**; cập nhật trong cùng thay đổi với việc chốt; không chép lịch sử thảo luận |
  | **Nhật ký** | File mốc | Ghi thêm, chia mục theo vai trò chủ |
  | **Kết quả** | `test.md` | Kết quả kiểm thử cuối phase |
  | **Sinh** | Mục lục `README.md`, `AGENTS.md`, file mỏng của agent, `charter.lock` | CLI `charter` sinh; không sửa tay |
  | **Cấu hình** | `charter.toml` | Chủ dự án làm chủ |

## DC-2. Mã định danh và tên file

- **[DC-2a]**

  | Loại | Mã | Tên file |
  |---|---|---|
  | Yêu cầu | `REQ-0001` | `REQ-0001-<slug>.md` trong `doc:requirements` |
  | Spec | `SPEC-0001` | `SPEC-0001-<slug>.md` trong `doc:specs` |
  | Phase | `PH-01` | `phase-01/phase.md` trong `doc:phases` |
  | Mốc | `PH-01/M2` | `phase-01/m2-<slug>.md` |
  | Checkpoint | `CP-01-1` | `phase-01/cp-01-1-<slug>.md` |
  | Vấn đề | `ISS-01-3` | Một dòng trong mục *Vấn đề* của file mốc hoặc `test.md` |
  | Quyết định | `D-001` | Một dòng trong `doc:decisions` |
  | Mục luật | `[WF-3c]` | Trong file rule của kit |

- **[DC-2b]** Tên file **ASCII kebab-case**, có mã ở đầu; không dấu, không khoảng trắng. Nội dung viết theo `language` trong `charter.toml`; tên mục và bảng đầu của mẫu cố định tiếng Việt ở mọi dự án.
- **[DC-2c]** Dùng mã để link chéo và nhắc tới trong chat, commit, PR. **Mã không bao giờ dùng lại**: mã đã cấp rồi hủy thì mã kế tiếp vẫn tăng tiếp.

## DC-3. Bảng đầu tài liệu duyệt

- **[DC-3a]** Ngay dưới tiêu đề là bảng hai cột. Mọi loại đều có dòng **Trạng thái**, **Tạo**, **Duyệt**, **Cập nhật**; các dòng khác theo mẫu của từng loại.

## DC-4. Dòng Cập nhật, Duyệt và mục Lịch sử

- **[DC-4a]** Định dạng chung: `<ngày> · <nguồn> — <đổi gì / duyệt gì, tối đa một dòng>`. Nguồn là mã `REQ-`, `PH-<NN>/M<k>`, `CP-`, `D-`.
- **[DC-4b]** Mỗi lần **nội dung** thay đổi (quy tắc, phạm vi, trạng thái, kết quả duyệt):
  1. thêm một dòng vào *Lịch sử* ở cuối tài liệu (cột Ngày · Nguồn · Thay đổi · Duyệt). Lịch sử **chỉ ghi thêm**, không sửa hay xóa dòng cũ;
  2. ghi đè dòng **Cập nhật** ở bảng đầu bằng đúng dòng đó.

  Sửa chính tả hay định dạng thì không ghi.
- **[DC-4c]** **Duyệt** ở bảng đầu là lần duyệt gần nhất. Ô Duyệt của dòng cuối Lịch sử còn trống thì dòng **Duyệt** giữ lần trước và **Trạng thái** là `Chờ duyệt`. Ngày Cập nhật mới hơn ngày Duyệt nghĩa là có phần chờ duyệt.

## DC-5. Sửa thân tài liệu

- **[DC-5a]**

  | Loại | Cách sửa thân |
  |---|---|
  | REQ | *Nguyên văn* không sửa; yêu cầu bổ sung thì thêm mục *Bổ sung `<ngày>`*. Bảng *Đối chiếu* sửa tại chỗ |
  | SPEC | Ghi đè cho đúng hiện tại; bản cũ xem bằng Lịch sử + `git log`. Sửa sau duyệt thì trạng thái về `Chờ duyệt` |
  | Phase | Bảng mốc, DoD, phạm vi sửa tại chỗ; đổi DoD / phạm vi phải duyệt lại |
  | File mốc | Mỗi vai trò chỉ ghi thêm vào mục của mình [WF-10a] |
  | Mục *Vấn đề* (file mốc, `test.md`) | `orchestrator` thêm dòng cho vấn đề mới; chỉ sửa cột Trạng thái / Chuỗi vai trò của dòng đã có |
  | Checkpoint | Trước khi duyệt: sửa thoải mái. Sau khi duyệt: không sửa thiết kế; điều chỉnh nhỏ thì thêm mục *Điều chỉnh sau duyệt*, thay đổi lớn thì mở checkpoint mới |

## DC-6. Không xóa

- **[DC-6a]** REQ, SPEC, phase, file mốc, checkpoint, `summary.md` không bao giờ bị xóa; chỉ đổi trạng thái (`Hủy`, `Ngừng dùng`, `Từ chối`, `Trùng với …`, `Thay bởi …`) kèm lý do.

## DC-7. Nội dung đã chốt ghi vào đâu

- **[DC-7a]**

  | Nội dung đã chốt | Ghi vào |
  |---|---|
  | Thành phần hệ thống, routing, cách các service gọi nhau, xác thực, quy ước chung | `doc:architecture` |
  | Cấu trúc, bảng dữ liệu, cấu hình, biến môi trường, quy ước code của một repo | `doc:repositories` `<repo>.md` |
  | API / event hiện hành của một service | `doc:contracts` `<service>.md` |
  | Mã lỗi dùng chung | `doc:contracts` `errors.md` |
  | Cách chạy local, công cụ dev | `doc:development` |
  | Server, môi trường, CI/CD, tên secret (không giá trị), tác vụ định kỳ | `doc:deployment` |
  | Quy trình phát hành, thứ tự deploy, quy tắc migration | `doc:release` |
  | Thao tác quản trị, xử lý sự cố | `doc:operations` |
  | Thuật ngữ (vi / en / mã) | `doc:glossary` |
  | Quyền theo môi trường, host, tài khoản dùng cho việc gì | `doc:access` (giá trị bí mật ở `access.local.md`) |
  | Quy tắc nghiệp vụ | SPEC tương ứng |
  | Lý do mọi quyết định | Một dòng `D-` trong `doc:decisions` |
  | Việc phát hiện mà chưa làm | `doc:backlog` |

- **[DC-7b]** Một nội dung chỉ ở một chỗ; chỗ khác link tới.

## DC-8. Quyết định

- **[DC-8a]** Mỗi quyết định một dòng: Mã · Ngày · Loại · Quyết định · Nguồn · Trạng thái. **Loại** chọn trong danh sách cố định: Nghiệp vụ, Giao diện, Kiến trúc, Hạ tầng, Quy trình, Phạm vi.
- **[DC-8b]** Không sửa nội dung quyết định cũ: thêm dòng mới, dòng cũ chuyển trạng thái từ `Hiệu lực` sang `Thay bởi D-<mới>`.
- **[DC-8c]** Ràng buộc riêng của dự án (ví dụ "chưa deploy prod") là dòng loại *Phạm vi* / *Quy trình* còn `Hiệu lực` [IX-1c].

## DC-9. Khuôn cứng và khuôn mở

- **[DC-9a]**

  | Mức | Tài liệu | Quy định |
  |---|---|---|
  | **Khuôn cứng** | REQ, SPEC, phase, file mốc, checkpoint, `test.md`, `summary.md`, ghi chú phát hành, `doc:contracts` (`<service>.md`, `errors.md`), `doc:repositories`, `doc:decisions`, `doc:backlog`, `doc:glossary`, `doc:access` | Giữ đúng bảng đầu, tên và thứ tự các mục của mẫu. Mục không phát sinh thì không ghi; không thêm mục tự đặt ở cấp chính |
  | **Khuôn mở** | `doc:architecture`, `doc:development`, `doc:deployment`, `doc:release`, `doc:operations` | Tên mục, thứ tự, cách trình bày do dự án tự quyết theo công nghệ; chỉ bắt buộc phủ nội dung tối thiểu [DC-9b] |

- **[DC-9b]** Nội dung tối thiểu của tài liệu khuôn mở:

  | Tài liệu | Phải trả lời được |
  |---|---|
  | `doc:architecture` | Hệ thống gồm những thành phần nào (kèm sơ đồ); các thành phần giao tiếp thế nào; xác thực / phân quyền; dữ liệu lưu ở đâu; quy ước chung toàn hệ thống |
  | `doc:development` | Công cụ cần cài; lấy code (clone vào `src/`); chạy local; chạy test; dữ liệu / secret local lấy ở đâu |
  | `doc:deployment` | Các môi trường; hạ tầng và công cụ; CI/CD; cách xác nhận phiên bản đang chạy trên từng môi trường; tên secret và nơi lưu (không ghi giá trị); script trung tâm; dựng môi trường mới từ đầu; tác vụ định kỳ (nếu có) |
  | `doc:release` | Cách đánh phiên bản; thứ tự deploy; migration dữ liệu; rollback |
  | `doc:operations` | Thao tác quản trị thường gặp; xử lý sự cố đã biết |

- **[DC-9c]** Luật trỏ tới tài liệu khuôn mở ở cấp tài liệu (`doc:deployment`), không trỏ tới tên mục; tìm theo nội dung. `reviewer` kiểm nội dung tối thiểu khi tài liệu khuôn mở thay đổi.

## DC-10. Tối thiểu

- **[DC-10a]** Tài liệu chỉ tạo khi bước tương ứng thật sự xảy ra. Tài liệu theo việc (REQ, SPEC, phase, file mốc, `test.md`, `summary.md`) và tùy chọn (prototype, checkpoint, ghi chú phát hành, `doc:tests`) do vai trò chủ tạo từ mẫu khi tới bước đó.
- **[DC-10b]** Mục không phát sinh thì không ghi.

## DC-11. File sinh

- **[DC-11a]** `AGENTS.md`, file mỏng của agent, mục lục `README.md`, `charter.lock` không sửa tay. Mục lục sinh bằng `charter index`; điểm vào agent sinh bằng `charter agent` / `charter sync`.
- **[DC-11b]** Có tài liệu mới hoặc tài liệu đổi trạng thái thì `orchestrator` chạy `charter index` rồi `charter check` trước mỗi commit / PR ở repo tài liệu.
