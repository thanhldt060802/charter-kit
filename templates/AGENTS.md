<!-- Sinh bởi charter-kit v{{kit_version}} — không sửa tay, chạy `charter init` -->
# {{project_name}} — điểm vào cho agent

Dự án dùng charter-kit, gắn ở `.charter/` (submodule ghim tag). Luật đọc thẳng từ `.charter/rules/`; không sửa `.charter/` [AS-5a].

## Đọc ở đầu phiên

Theo [IX-1a]:

1. File này: bảng *Mã tài liệu*, danh sách vai trò.
2. `.charter/rules/00-index.md`.
3. Mục lục `doc:phases` (`README.md` của thư mục phase): phase đang chạy, trạng thái từng mốc, vấn đề ISS chưa đóng, ràng buộc còn *Hiệu lực* trong `doc:decisions`.
4. `phase.md` của phase đang chạy và các file mốc đang `Đang làm` / `Chờ làm rõ` / `Chờ PR`.

## Agent chính

Agent chính (phiên làm việc với chủ dự án) luôn đóng vai `orchestrator`, làm theo `.charter/agents/orchestrator.md` [WF-4a].

## Mã tài liệu

Luật trỏ tới tài liệu bằng `doc:<mã>`; đường dẫn thật ở bảng dưới [IX-2a]. Không đoán đường dẫn.

{{docs_table}}

## Vai trò

{{roles_table}}

## Ràng buộc đang hiệu lực

Dòng loại *Phạm vi* / *Quy trình* còn *Hiệu lực* trong `doc:decisions`, gom ở mục lục `doc:phases` [IX-1c].
