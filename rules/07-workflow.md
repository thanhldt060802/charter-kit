# 07 — Quy trình làm việc (`WF`)

Tài liệu: `doc:phases`, `doc:decisions`, `doc:backlog`.

Việc của từng vai trò: `.charter/agents/<vai-trò>.md`. Cấu trúc từng loại tài liệu: mẫu trong `.charter/templates/`.

## WF-1. Các bước và cổng duyệt

- **[WF-1a]**

  | # | Bước | Vai trò | Tài liệu sinh / cập nhật | Chủ dự án |
  |---|---|---|---|---|
  | 1 | Nhận yêu cầu | `orchestrator` | Chuyển nguyên văn cho `spec-writer` ghi `REQ-<NNNN>` | — |
  | 2 | Đặc tả | `spec-writer` | `SPEC-<NNNN>` (+ prototype, *Contract đề xuất*), thuật ngữ mới; bảng *Đối chiếu* trong REQ | ⛔ duyệt spec |
  | 3 | Lên kế hoạch | `planner` | `phase.md`: spec nào, DoD đo được, danh sách mốc M1..Mk | ⛔ duyệt phase |
  | 4 | Triển khai từng mốc | `implementer` | Code trên nhánh của mốc; file mốc; `doc:contracts` và tài liệu sống; checkpoint khi cần chọn phương án kỹ thuật; kiểm thử local (tầng 1) | ⛔ duyệt checkpoint (nếu có) |
  | 5 | Review | `reviewer` | Đối chiếu diff với SPEC, mốc, checkpoint, quy ước, quyền sở hữu tài liệu; kiểm tầng 1 đã chạy đủ ca → *Kết quả review*; chưa sạch thì trả về | — |
  | 6 | PR | `orchestrator` | PR ở mỗi repo bị đổi, gồm repo tài liệu | ⛔ approve + merge |
  | 6b | Kiểm trên dev | `tester` | Sau khi CD deploy: kiểm mốc trên dev (tầng 2) → *Kiểm trên dev* trong file mốc | — |
  | 7 | Kiểm thử phase | `tester` | `test.md`: hồi quy + mọi ca DoD + đối chiếu REQ (tầng 3) | — |
  | 8 | Tổng kết | `planner` | `summary.md` (kèm danh sách SPEC / REQ cần chuyển trạng thái [RS-5f]); cập nhật Backlog; phase → `Hoàn thành` | ⛔ duyệt tổng kết |

- **[WF-1b]** Bước 4 → 6b lặp lại cho từng mốc. Phase chỉ sang bước 7 khi mọi mốc đã `Đã kiểm trên dev` hoặc `Hoãn`; `orchestrator` xét điều kiện này trên nhánh `phase-<NN>/dev` [GP-1c].
- **[WF-1c]** Không chuyển bước khi cổng ⛔ chưa duyệt, kể cả với lỗi nhỏ. Agent không bao giờ tự merge.
- **[WF-1d]** Mọi vấn đề phát sinh ở bất kỳ bước nào đều đi qua `orchestrator` để phân loại và định tuyến. Không vai trò nào tự chuyển việc cho vai trò khác.
- **[WF-1e]** Thứ tự tài liệu: REQ → SPEC → phase → mốc (+ checkpoint khi cần) → code + PR → kiểm trên dev → `test.md` → `summary.md`.
  - Một REQ tách thành nhiều SPEC; một SPEC có thể được nhiều REQ sửa về sau.
  - Một phase làm một hoặc nhiều SPEC; một SPEC có thể trải qua nhiều phase. Phase không có spec mới (ví dụ trả nợ kỹ thuật) lấy phạm vi từ Backlog.

## WF-2. Phase và mốc

- **[WF-2a]** Trạng thái phase: `Nháp` → `Chờ duyệt` → `Đang làm` → `Kiểm thử` → `Hoàn thành` | `Hủy`. Chỉ `Hoàn thành` khi kiểm thử đạt hết và tổng kết đã duyệt; DoD chưa đạt thì không `Hoàn thành`.
- **[WF-2b]** `phase.md` là **kế hoạch**: mỗi mốc làm gì, spec / mục, DoD của mốc, thứ tự / phụ thuộc. Không có cột trạng thái thực hiện; trạng thái nằm ở bảng đầu từng file mốc, `charter index` gom lại.
- **[WF-2c]** Hoãn / bỏ mốc là thay đổi kế hoạch: `planner` đánh dấu *Hoãn* kèm lý do trong `phase.md`, chủ dự án duyệt lại. Kế hoạch của mốc cần đổi giữa chừng (thêm DoD, tách mốc): `implementer` ghi *Vướng mắc*, `orchestrator` chuyển cho `planner`.
- **[WF-2d]** File mốc tạo khi mốc bắt đầu: `orchestrator` giao mốc → `implementer` tạo `m<k>-<slug>.md` từ mẫu (trạng thái `Đang làm`) và nhánh `phase-<NN>/m<k>-<slug>` [GP-1a]. Mốc chưa bắt đầu thì chưa có file.
- **[WF-2e]** File mốc không chép kế hoạch: link về mốc trong `phase.md`, chỉ ghi những gì thật sự diễn ra, chỉ có các mục thực sự phát sinh.
- **[WF-2f]** Trạng thái mốc: `Chưa làm` → `Đang làm` ⇄ `Chờ làm rõ` → `Chờ PR` → `Đã merge` → `Đã kiểm trên dev` | `Hoãn`. Mốc còn vấn đề chưa đóng trong mục *Vấn đề* thì không lên được `Đã kiểm trên dev`.

## WF-3. Ba tầng kiểm thử

- **[WF-3a]**

  | Tầng | Khi nào | Vai trò | Nội dung | Ghi ở |
  |---|---|---|---|---|
  | 1. Local | Bước 4, trước review | `implementer` | Build, lint, unit test; chạy app ở local, kiểm từng ca theo DoD của mốc, kể cả luồng E2E | *Kiểm thử local* trong file mốc + *Kiểm thử đã chạy* trong PR |
  | 2. Dev theo mốc | Bước 6b, sau merge và CD deploy | `tester` | Kiểm nhanh sức khỏe hệ thống + các ca của mốc trên dev + các luồng bị ảnh hưởng (cột *Dùng ở* của contract [RS-6b]) | *Kiểm trên dev* trong file mốc |
  | 3. Dev cuối phase | Bước 7 | `tester` | Bộ hồi quy đầy đủ (`doc:tests`) + mọi ca DoD + đối chiếu REQ | `test.md` |

- **[WF-3b]** Tầng 1 không bỏ ca nào, kể cả luồng E2E, với lý do "đã có unit test".
- **[WF-3c]** Mốc chỉ đổi tài liệu, không có gì để chạy: bỏ tầng 2, ghi lý do trong file mốc.
- **[WF-3d]** `orchestrator` chỉ giao `tester` kiểm trên dev khi xác nhận đủ ba điều:
  1. PR của mốc đã merge ở mọi repo liên quan;
  2. workflow CI/CD của lần merge đó đã chạy xong và thành công;
  3. dev đang chạy đúng commit vừa merge, kiểm theo cách khai báo trong `doc:deployment` [EN-4a].

  Thiếu điều nào thì chờ hoặc báo chủ dự án; không kiểm trên bản cũ.
- **[WF-3e]** `orchestrator` tự kiểm trạng thái PR và CI/CD (ví dụ `gh pr view`, `gh run list`) ở đầu mỗi phiên, khi chủ dự án bảo tiếp tục, trước khi giao mốc sau và trước khi bắt đầu tầng 2. Chủ dự án báo PR đã merge thì chuyển bước ngay, nhưng không phụ thuộc vào việc được báo. Môi trường agent có cơ chế tự báo khi PR merge / CI lỗi thì dùng thêm.
- **[WF-3f]** Quyền khi kiểm thử theo `doc:access` [AS-1]: local làm thoải mái; môi trường dùng chung chỉ thao tác qua app / API.

## WF-4. Điều phối

- **[WF-4a]** Agent chính (phiên làm việc với chủ dự án) luôn đóng vai `orchestrator`, theo `.charter/agents/orchestrator.md`.
- **[WF-4b]** Agent nào không có cơ chế sub-agent thì các vai trò thành chế độ làm việc mà agent chính tự chuyển, vẫn theo đúng file vai trò và quyền sở hữu tài liệu [WF-10].

## WF-5. Theo dõi vấn đề

- **[WF-5a]** Mỗi vấn đề có mã `ISS-<NN>-<k>` (`NN` là số phase). Chỉ `orchestrator` cấp mã, lúc thêm dòng vào mục *Vấn đề*. Vấn đề được ghi ở hai chỗ:

  | Ghi gì | Ai ghi | Ở đâu |
  |---|---|---|
  | **Bằng chứng**: lỗi gì, tái hiện thế nào, mong đợi / thực tế | Vai trò phát hiện | Mục của chính nó: *Vướng mắc* (`implementer`), *Kết quả review* (`reviewer`), *Kiểm trên dev* (`tester`), *Lỗi phát hiện* (`tester`, trong `test.md`); không ghi mã ISS |
  | **Điều phối**: mã ISS, phân loại, chuỗi vai trò, trạng thái | `orchestrator` | Mục *Vấn đề* của file mốc; vấn đề không thuộc mốc nào (kiểm thử cuối phase) ở mục *Vấn đề* trong `test.md` |

- **[WF-5b]** Mỗi khi vấn đề sang bước kế tiếp, `orchestrator` chỉ sửa cột **Trạng thái**: `Mới` → `Đang ở <vai trò>` → `Chờ duyệt` → `Chờ PR` → `Đã sửa` → `Đã kiểm` | `Chuyển Backlog` | `Không phải lỗi`.
- **[WF-5c]** Không có sổ điều phối riêng; `charter index` gom mọi ISS chưa đóng của phase vào mục lục `doc:phases`.
- **[WF-5d]** Cột **Nguồn** của dòng *Vấn đề* trỏ về bằng chứng: tên mục + tên ca / dòng, ví dụ `Kiểm trên dev · <tên ca>`. `orchestrator` không sửa mục của vai trò khác.

## WF-6. Nguyên tắc định tuyến

- **[WF-6a]** **Đối chiếu trước, sửa sau.** Không giao thẳng cho `implementer`; trước hết xác định hành vi thực tế lệch với tài liệu nào.
- **[WF-6b]** **Thứ tự cố định, không đảo ngược:**

  ```
  spec-writer → planner → implementer (checkpoint nếu cần) → implementer (code) → reviewer → PR → tester
  ```

  Bỏ qua được bước không bị ảnh hưởng, nhưng không đi ngược. Ví dụ không sửa code trước rồi sửa spec cho khớp.
- **[WF-6c]** Mỗi bước có tài liệu thay đổi thì có cổng duyệt của bước đó.
- **[WF-6d]** Một vấn đề một chuỗi. Nhiều vấn đề cùng lúc thì xếp hàng theo mức độ: **Chặn > Lớn > Nhỏ**.
- **[WF-6e]** Vai trò phát hiện chỉ báo, không tự sửa phần ngoài quyền: ghi bằng chứng vào chỗ của mình [WF-5a] rồi trả về `orchestrator`.

## WF-7. Cây phân loại

- **[WF-7a]** `orchestrator` lấy bằng chứng từ vai trò phát hiện (log, bước tái hiện, mong đợi / thực tế) rồi trả lời lần lượt:

  | # | Câu hỏi | Đúng → kết luận | Chuỗi vai trò |
  |---|---|---|---|
  | 1 | Do môi trường (cấu hình, hạ tầng, dữ liệu, deploy), không do code? | Sự cố môi trường | `implementer` (deployment / ops); cần quyền server thì hỏi chủ dự án |
  | 2 | Ca kiểm thử hiểu sai SPEC? | Test sai | `tester` sửa ca; không đổi code |
  | 3 | SPEC / contract ghi rõ, code làm khác? | Code sai spec | `implementer` → `reviewer` → PR → `tester` |
  | 4 | SPEC không nói, mơ hồ hoặc tự mâu thuẫn? | Spec thiếu | `spec-writer` ⛔ → (`planner` nếu đổi mốc ⛔) → `implementer` → … |
  | 5 | SPEC rõ nhưng không đúng ý chủ dự án / lệch REQ? | Spec sai yêu cầu | `spec-writer` đối chiếu REQ, cần thì hỏi chủ dự án ⛔ → `planner` ⛔ → `implementer` → … |
  | 6 | Kế hoạch thiếu (DoD thiếu ca, chia mốc sai, sai thứ tự phụ thuộc)? | Kế hoạch sai | `planner` ⛔ → `implementer` → … |
  | 7 | Cần phương án kỹ thuật mới, hoặc checkpoint đã duyệt không còn đúng? | Thiết kế | `implementer` mở checkpoint mới (thay checkpoint cũ) ⛔ → code → … |
  | 8 | Ngoài phạm vi phase, hoặc lỗi có từ trước? | Ngoài phạm vi | `planner`: chặn DoD thì thêm mốc ⛔, không thì ghi Backlog |
  | 9 | Vấn đề do luật / mẫu của kit (thiếu, không hợp lý, mơ hồ, mâu thuẫn, thừa)? | **Quy trình** (nhãn thêm, không thay kết luận 1–8) | Vẫn xử lý cho dự án theo câu 1–8 (hoặc theo cách hợp lý nhất khi luật vướng, ghi rõ lý do); dòng ISS gắn nhãn **Quy trình** + loại góp ý [WF-12]. Luật thiếu đường xử lý thì hỏi chủ dự án. Không ai trong dự án sửa `.charter/` |

- **[WF-7b]** Mức độ:
  - **Chặn:** dev hỏng, mất dữ liệu, chặn mọi việc khác. Ưu tiên trước; có thể đề xuất revert PR, và revert cũng là một PR chủ dự án duyệt.
  - **Lớn:** phải đổi spec hoặc kế hoạch.
  - **Nhỏ:** code sai spec, sửa trong phạm vi mốc.
- **[WF-7c]** Khi nào gắn nhãn **Quy trình**:

  | Tình huống | Kết luận |
  |---|---|
  | Kit **không có** luật / mục mẫu cho việc này | + **Quy trình** (thiếu luật) |
  | Kit **có** luật / mục mẫu, nhưng vai trò làm sót | **Không** gắn: lỗi khi làm, không phải lỗi kit |
  | Kit có luật, vai trò làm đúng theo luật mà vẫn sót / hiểu sai | + **Quy trình** (mơ hồ / chưa đủ) |
  | Cùng một kiểu sót **lặp lại** qua nhiều tài liệu / phase dù kit đã có luật | + **Quy trình** (mơ hồ): cách viết luật có vấn đề |

  Một lần làm sót chưa phải bằng chứng luật mơ hồ.

## WF-8. Danh mục tình huống

- **[WF-8a]**

  | Giai đoạn | Tình huống | Xử lý |
  |---|---|---|
  | Yêu cầu / spec | Yêu cầu mơ hồ; mâu thuẫn spec hiện hành; yêu cầu mới giữa phase | [RS-1b], [RS-1c], [RS-2b] |
  | Duyệt | Chủ dự án từ chối / góp ý spec, phase, checkpoint, tổng kết | Về đúng chủ tài liệu, sửa, duyệt lại |
  | | Chủ dự án góp ý trong PR | `orchestrator` phân loại góp ý theo [WF-7a] (có thể là code sai hoặc spec cần đổi) |
  | Triển khai | Vướng mắc khi code / kiểm thử local | `implementer` ghi *Vướng mắc*, mốc → `Chờ làm rõ`, dừng trên nhánh (chưa PR) → phân loại → sau khi tài liệu được duyệt, tiếp tục trên cùng nhánh, chạy lại tầng 1 cho cả phần cũ bị ảnh hưởng |
  | | Thiếu quyền / thông tin (secret, server) | Về `orchestrator` → hỏi chủ dự án [AS-8a] |
  | | Cần sửa thư viện dùng chung trước | `planner` sắp lại thứ tự mốc / thứ tự merge (thư viện → service → tài liệu) |
  | Review | Diff lệch kế hoạch hoặc quy ước; thiếu ca tầng 1 | Trả `implementer` |
  | | Review phát hiện spec có lỗ hổng | Câu 4 → `spec-writer` |
  | | Vai trò sửa file ngoài quyền | Trả lại, hoàn tác phần đó, chuyển đúng chủ |
  | PR / CI / CD | CI đỏ | `implementer` |
  | | CD lỗi, deploy không lên | Câu 1 → `implementer`; cần thao tác server thì hỏi chủ dự án |
  | Kiểm trên dev | Lỗi khi kiểm mốc | [WF-7a], chuỗi theo kết quả |
  | | Mốc mới làm hỏng luồng của mốc cũ | Tìm mốc gây ra; sửa trong mốc hiện tại; `tester` kiểm lại luồng bị ảnh hưởng (cột *Dùng ở*) |
  | | Lỗi chặn trên dev | Đề xuất revert PR ⛔, rồi xử lý như lỗi thường |
  | | Dữ liệu test làm bẩn môi trường dùng chung | `tester` dọn qua app / API theo `doc:access`; không dọn được thì báo → `planner` ghi Backlog |
  | | Test đạt nhưng chủ dự án dùng thử thấy không như mong muốn | Câu 5 |
  | Spec đổi khi đã có mốc merge | Thay đổi chạm phần đã làm | [WF-9a]: mốc chưa đóng thì mở rộng, mốc đã đóng thì `planner` thêm mốc mới ⛔ → `tester` kiểm lại phần cũ |
  | Cuối phase | Kiểm thử cuối còn lỗi | [WF-9a] dòng tầng 3; hoặc chuyển Backlog khi chủ dự án chấp thuận. DoD chưa đạt thì phase không được `Hoàn thành` |
  | Gộp merge | Chủ dự án chưa muốn merge PR, muốn làm tiếp mốc sau | [WF-9b]: mốc giữ `Chờ PR`, mốc sau bắt đầu ngay |
  | Quy trình | Luật của kit làm vướng, mâu thuẫn, hoặc không có đường xử lý | Câu 9 |
  | An toàn | Lộ secret; thao tác trên prod thuộc các trường hợp ở [AS-4a] | Dừng mọi việc, báo chủ dự án ngay [AS-4a] |
  | Xung đột vai trò | Hai vai trò cùng cần sửa một tài liệu | Chỉ chủ tài liệu sửa; các yêu cầu xếp hàng, làm lần lượt |

## WF-9. Mốc đã đóng và làm song song

- **[WF-9a]** Lỗi chạm vào một mốc: tiêu chí là mốc đó **đã đóng chưa**, không phải mốc cuối hay không.

  | Tình huống | Xử lý |
  |---|---|
  | Mốc **chưa** `Đã kiểm trên dev` | Mở rộng mốc đó: `planner` thêm ca vào DoD của mốc ⛔; sửa trên nhánh `phase-<NN>/m<k>-fix-<slug>` nếu nhánh cũ đã merge |
  | Mốc **đã** `Đã kiểm trên dev` | Mốc mới ⛔. Mốc đã đóng không mở lại |
  | ISS phát hiện ở kiểm thử cuối phase (tầng 3) | Mốc mới ⛔; phase quay từ `Kiểm thử` về `Đang làm`; ISS ghi trong `test.md`; mốc mới đóng xong thì chạy lại tầng 3 |

- **[WF-9b]** Quy trình chỉ bắt buộc thứ tự **bên trong một mốc** (triển khai → review → PR → merge → kiểm trên dev) và các cổng duyệt. Giữa các mốc:
  - mốc đang `Chờ PR` thì `orchestrator` vẫn giao được mốc sau;
  - mốc sau không phụ thuộc code mốc trước: nhánh tạo từ nhánh nền, các PR độc lập;
  - mốc sau cần code mốc trước: PR xếp chồng [GP-3a];
  - kiểm trên dev chỉ làm sau khi merge; các mốc merge cùng lúc thì kiểm cùng đợt, kết quả vẫn ghi riêng vào file từng mốc;
  - kiểm thử cuối phase chỉ bắt đầu khi mọi mốc đã merge và `Đã kiểm trên dev`.
- **[WF-9c]** Khi chủ dự án chọn gộp nhiều mốc, `orchestrator` nêu đánh đổi: gộp càng nhiều thì lỗi lộ ra ở tầng 2 càng muộn và càng khó xác định mốc gây ra; PR xếp chồng dễ xung đột khi PR trước phải sửa nhiều. Nên gộp mốc nhỏ hoặc liên quan chặt; mốc lớn / rủi ro nên merge và kiểm riêng.

## WF-10. Chủ sở hữu tài liệu

- **[WF-10a]** Mỗi tài liệu (hoặc mục trong tài liệu nhật ký) có đúng một vai trò làm chủ. Chỉ chủ được sửa; vai trò khác chỉ đọc hoặc đề xuất.

  | Tài liệu / vùng | Chủ |
  |---|---|
  | REQ, SPEC, prototype, `doc:glossary` | `spec-writer` |
  | `phase.md`, `summary.md`, `doc:backlog`, `doc:release`, `doc:releases` | `planner` |
  | Code trong `src/`, checkpoint, `doc:contracts`, `doc:architecture`, `doc:repositories`, `doc:development`, `doc:deployment`, `doc:operations`; file mốc (bảng đầu, *Triển khai*, *Vướng mắc*, *Kiểm thử local*) | `implementer` |
  | *Kết quả review* trong file mốc | `reviewer` |
  | `test.md` (trừ mục *Vấn đề*), `doc:tests`, *Kiểm trên dev* trong file mốc | `tester` |
  | Mục *Vấn đề* trong file mốc và trong `test.md` | `orchestrator` |
  | `doc:decisions` | Chỉ ghi thêm: vai trò làm chủ tài liệu nguồn ghi dòng của quyết định đó; không sửa dòng của vai trò khác |
  | Đường dẫn ngoài tài liệu trong repo tài liệu | Vai trò dự án khai báo trong `[owners]` của `charter.toml` |
  | `doc:access`, `access.local.md`, `charter.toml` | Chủ dự án; agent chỉ đề xuất |
  | `AGENTS.md`, file mỏng của agent, mục lục `README.md`, `charter.lock` | CLI `charter`; không ai sửa tay |

- **[WF-10b]** Bảng đầu file mốc do `implementer` cập nhật, trừ trạng thái `Đã kiểm trên dev` do `tester` đặt.
- **[WF-10c]** Không phải chủ mà thấy cần sửa: không sửa trực tiếp. Ghi đề xuất vào chỗ của mình (*Vướng mắc*, *Kết quả review*, *Kiểm trên dev*, *Lỗi phát hiện*) → `orchestrator` chuyển cho chủ. Ví dụ `tester` thấy việc ngoài phạm vi thì không tự thêm vào Backlog; `planner` ghi.
- **[WF-10d]** Kiểm soát: `reviewer` kiểm diff không có file ngoài quyền của vai trò đã sửa; commit ghi vai trò [GP-4a] để `charter check` đối chiếu.

## WF-11. Checkpoint và quyết định

- **[WF-11a]** Checkpoint **chỉ dùng để chọn phương án kỹ thuật** cho một mốc khi nghiệp vụ không đổi; chủ là `implementer`. Mở checkpoint khi: cần chọn giữa các phương án kỹ thuật, đổi kiến trúc [AR-2a], hoặc checkpoint đã duyệt không còn đúng (checkpoint mới thay checkpoint cũ). Đổi nghiệp vụ đi vào SPEC (`spec-writer`); đổi phạm vi đi vào `phase.md` (`planner`).
- **[WF-11b]** Lý do của mọi quyết định đã chốt được ghi thành một dòng `D-<NNN>` trong `doc:decisions`, nguồn trỏ tới nơi có bối cảnh (checkpoint, file mốc, phase…). Không dùng file ADR riêng. Cách ghi: [DC-8].

## WF-12. Góp ý cho quy trình

- **[WF-12a]** Loại góp ý cho kit:

  | Loại | Dấu hiệu |
  |---|---|
  | Thiếu luật | Phải làm lại, hỏi lại cùng một chuyện, tình huống không có đường xử lý |
  | Không hợp lý | Theo đúng luật mà kết quả tệ hơn, hoặc phải phá luật mới làm được |
  | Mơ hồ | Agent hiểu khác ý chủ dự án; hai vai trò hiểu hai cách |
  | Mâu thuẫn | Hai luật chỉ hai hướng ngược nhau |
  | Thừa / nhiễu | Tài liệu / mục không ai đọc, luật chưa từng áp dụng, agent bị phân tâm |

  Thiếu **thông tin dự án** (ví dụ `doc:deployment` thiếu bước, `doc:access` thiếu host) không phải góp ý cho kit: sửa ngay trong tài liệu dự án.
- **[WF-12b]** Cuối phase, `planner` gom các ISS nhãn *Quy trình* vào mục *Góp ý cho quy trình* của `summary.md`, duyệt cùng tổng kết. Mỗi góp ý ghi: loại, luật / mẫu liên quan (mã `[XX-nx]`), bằng chứng (ISS, mốc), đề xuất sửa.
- **[WF-12c]** Chủ dự án chọn góp ý đáng xử lý và đưa sang kit trong một phiên riêng tại repo `charter-kit`. Phiên dự án không sửa kit [AS-5a].
