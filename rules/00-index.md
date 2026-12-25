# 00 — Bản đồ luật (`IX`)

Điểm bắt đầu của mọi phiên. File này chỉ đường; nội dung luật nằm ở các file 01–11.

## IX-1. Đọc ở đầu phiên

- **[IX-1a]** Đọc theo thứ tự:
  1. `AGENTS.md`: bảng *Mã tài liệu*, danh sách vai trò;
  2. file này;
  3. mục lục `doc:phases` (`README.md` của thư mục phase): phase đang chạy, trạng thái từng mốc, vấn đề ISS chưa đóng, ràng buộc còn *Hiệu lực* trong `doc:decisions`;
  4. `phase.md` của phase đang chạy và các file mốc đang `Đang làm` / `Chờ làm rõ` / `Chờ PR`.
- **[IX-1b]** Trước khi làm việc khác, agent chính kiểm định danh tài khoản [AS-7] và tự kiểm trạng thái PR, CI/CD [WF-3e].
- **[IX-1c]** Ràng buộc loại *Phạm vi* / *Quy trình* còn *Hiệu lực* trong `doc:decisions` là ràng buộc riêng của dự án; áp dụng cho tới khi có dòng *Thay bởi*.

## IX-2. Mã

- **[IX-2a]** `doc:<mã>` là mã tài liệu. Đường dẫn thật tra ở bảng *Mã tài liệu* trong `AGENTS.md` (sinh từ `charter.toml`). Không đoán đường dẫn.

  | Mã | Tài liệu |
  |---|---|
  | `requirements` | Thư mục yêu cầu `REQ-*` |
  | `specs` | Thư mục spec `SPEC-*` |
  | `prototypes` | Thư mục prototype theo spec |
  | `contracts` | Thư mục contract theo service, gồm `errors.md` |
  | `architecture` | Kiến trúc hệ thống |
  | `repositories` | Thư mục tài liệu từng repo code |
  | `development` | Chạy local, công cụ dev |
  | `deployment` | Môi trường, hạ tầng, CI/CD |
  | `release` | Quy trình phát hành |
  | `releases` | Thư mục ghi chú phát hành |
  | `operations` | Vận hành, xử lý sự cố |
  | `glossary` | Thuật ngữ |
  | `phases` | Thư mục phase |
  | `backlog` | Backlog |
  | `decisions` | Mục lục quyết định `D-*` |
  | `tests` | Bộ kiểm thử hồi quy |
  | `access` | Ma trận quyền (`access.md`; giá trị bí mật ở `access.local.md`) |

- **[IX-2b]** Mỗi mục luật có mã cố định `[XX-nx]`: tiền tố của file, số mục, chữ cái của ý. Tài liệu dự án, commit, PR, ISS nhắc tới luật bằng mã này.

  | Tiền tố | File |
  |---|---|
  | `IX` | `00-index` |
  | `AR` | `01-architecture` |
  | `RP` | `02-repositories` |
  | `RS` | `03-requirements-and-specs` |
  | `EN` | `04-environments` |
  | `RL` | `05-release` |
  | `OP` | `06-operations` |
  | `WF` | `07-workflow` |
  | `AS` | `08-access-and-safety` |
  | `GP` | `09-git-and-pr` |
  | `DC` | `10-documentation` |
  | `RT` | `11-reporting` |

## IX-3. Việc gì đọc gì

| Việc | Rule | Tài liệu |
|---|---|---|
| Nhận yêu cầu; viết / sửa REQ, SPEC, prototype, contract, thuật ngữ | 03 | `doc:requirements`, `doc:specs`, `doc:prototypes`, `doc:contracts`, `doc:glossary` |
| Sửa nhiều service; đổi kiến trúc | 01 | `doc:architecture` |
| Lấy code, tạo repo mới, quy ước code | 02 | `doc:repositories`, `charter.toml` |
| Đổi cấu hình, chạy local, hạ tầng | 04 | `doc:development`, `doc:deployment` |
| Phát hành | 05 | `doc:release`, `doc:releases` |
| Thao tác vận hành, sự cố | 06 | `doc:operations` |
| Lập kế hoạch, triển khai mốc, review, kiểm thử, xử lý vấn đề, checkpoint, quyết định | 07 | `doc:phases`, `doc:decisions`, `doc:backlog` |
| Thao tác trên môi trường, secret, tài khoản | 08 | `doc:access` |
| Nhánh, commit, PR | 09 | `charter.toml` |
| Viết / sửa bất kỳ tài liệu nào | 10 | — |
| Báo cáo cuối việc | 11 | — |
| Làm một vai trò | `.charter/agents/<vai-trò>.md` | — |

## IX-4. Khi luật vướng

- **[IX-4a]** Luật thiếu, mâu thuẫn, mơ hồ hoặc làm vướng: không sửa `.charter/` [AS-5]; xử lý theo câu 9 của cây phân loại [WF-7a].
