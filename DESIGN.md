# charter-kit — Tài liệu thiết kế

| | |
|---|---|
| **Mục tiêu** | Bộ luật và khung tài liệu chung để agent AI phát triển mọi dự án ứng dụng (web, app, game, dịch vụ) theo một quy trình có duyệt |
| **Trạng thái** | Đã duyệt |
| **Tạo** | 2026-12-25 · trao đổi thiết kế với chủ dự án |
| **Duyệt** | 2026-12-25 · trao đổi thiết kế — duyệt thiết kế, chốt Q1–Q5 |
| **Cập nhật** | 2026-12-28 · trao đổi thiết kế — Chốt `[owners]` của dự án trong `charter.toml` (Q17) và cột / mục của `glossary.md` (Q18); sửa lỗi link mã hóa URL, ghi đè README viết tay, `check` dừng khi file đã track bị xóa; `[owners]` không chồng lên `doc:`; v0.1.2 (mục 7.10, 7.11, 12) |

> Tài liệu này dùng luôn khuôn *tài liệu duyệt* mà kit định nghĩa (bảng đầu + Lịch sử ở cuối).

---

## 1. Mục tiêu và phạm vi

**Vấn đề.** Khi bắt đầu một dự án, tài liệu và luật làm việc của agent thường thiếu và được vá dần: yêu cầu ban đầu chốt qua chat, tài liệu bổ sung khi đã gặp vấn đề, quyền truy cập (SSH, DB, server) nằm rải rác. Kết quả là quy trình không đồng nhất giữa các dự án và khó tra cứu, đối chiếu về sau.

**Mục tiêu.**

1. Một repo dùng chung cho mọi dự án, cắm vào dự án là có ngay: luật làm việc, vai trò sub-agent, khung tài liệu đầy đủ kèm mẫu.
2. Agent tự làm các bước từ nhận yêu cầu tới mở PR. Chủ dự án chỉ duyệt ở các cổng: spec, phase, checkpoint, PR, tổng kết.
3. Tài liệu có cấu trúc cố định, cùng khuôn, mỗi nội dung ở đúng một chỗ; người và agent tra cứu, đối chiếu được nhanh.
4. Nâng version kit không làm hỏng tài liệu đang có của dự án.

**Ngoài phạm vi.** Kit không chứa code ứng dụng, không quyết định công nghệ của dự án, không thay CI/CD của từng repo code.

## 2. Nguyên tắc

| # | Nguyên tắc |
|---|---|
| N1 | **Kit không bị sửa trong dự án.** Agent của dự án chỉ đọc `.charter/`, không bao giờ sửa kit, kể cả khi thấy luật sai: nó ghi góp ý. Cập nhật kit là việc của **một phiên riêng mở tại repo `charter-kit`**, phát hành version mới (mục 13.2). |
| N2 | **Luật chung nằm ở kit; thông tin dự án nằm ở tài liệu dự án.** Rules trỏ tới tài liệu qua mã cố định, không chép nội dung. |
| N3 | **Tài liệu dự án chỉ được tạo khi thiếu, không bao giờ bị ghi đè** bởi kit. |
| N4 | **Rules và vai trò chỉ có một nguồn là `.charter/`**; agent đọc thẳng từ đó, không chép ra dự án. File điểm vào của agent là file mỏng, luôn sinh lại được, không sửa tay. |
| N5 | **Một nội dung chỉ ở một chỗ**; chỗ khác link tới. |
| N6 | **Agent không bao giờ tự merge.** Mọi thay đổi code và tài liệu đi qua PR do chủ dự án duyệt. |
| N7 | **Không có secret trong file có commit.** Giá trị bí mật chỉ ở file `*.local.md` (gitignore). |
| N8 | **Tối thiểu, chỉ thêm khi đau.** Tài liệu chỉ được tạo khi bước tương ứng thật sự xảy ra; mục trống thì không ghi. Luật hoặc tài liệu mới chỉ được thêm vào kit khi thiếu nó đã gây lỗi thật; phần không ai đọc thì bỏ. |

## 3. Mô hình

### 3.1. Ba lớp

| Lớp | Nằm ở | Sở hữu | Khi nâng version kit |
|---|---|---|---|
| **Kit**: rules, vai trò agent, mẫu, CLI | Repo `charter-kit`, gắn vào dự án ở `.charter/` | Kit | Đổi theo tag |
| **Tài liệu dự án**: `docs/`, `task-phases/`, `access*.md` | Repo tài liệu của dự án | Dự án; sinh một lần từ mẫu rồi tự viết tiếp | Không bị đụng |
| **Điểm vào agent**: `AGENTS.md`, `CLAUDE.md` + `.claude/`, `GEMINI.md` + `.gemini/`… | Repo tài liệu của dự án | Sinh từ kit (file mỏng, trỏ về `.charter/`) | Sinh lại (`charter sync`) |

### 3.2. Quản lý tập trung từ repo tài liệu

- Mỗi dự án có **một repo tài liệu gốc**, ví dụ `plexo`. Kit chỉ gắn vào repo này, dưới dạng **git submodule ghim tag** ở `.charter/`. Không gắn vào repo code.
- **Mọi repo code clone vào `src/`** của repo tài liệu (`src/` nằm trong `.gitignore`). Mỗi repo code vẫn là git repo riêng, remote riêng, nhánh riêng.
- Agent **luôn làm việc từ gốc repo tài liệu**, nên cùng lúc thấy rules, tài liệu và code của mọi repo. Mở thẳng một repo code thì agent không có rules; luật `02-repositories` cấm làm vậy.

```
<du-an>/                 ← repo tài liệu, agent làm việc ở đây
├── .charter/            ← charter-kit (submodule, ghim tag)
├── docs/ · task-phases/ ← tài liệu dự án
└── src/
    ├── <repo-be-1>/     ← git repo riêng
    ├── <repo-fe-1>/
    └── …
```

### 3.3. Cài vào dự án

```bash
git submodule add <url-repo-charter-kit> .charter
git -C .charter checkout v1.0.0
.charter/bin/charter init           # tạo docs/, task-phases/, access*.md, charter.toml (chỉ phần còn thiếu) + AGENTS.md
.charter/bin/charter agent claude   # sinh CLAUDE.md + .claude/ (file mỏng), ghi charter.lock
.charter/bin/charter agent gemini   # (nếu dùng thêm) sinh GEMINI.md + .gemini/
```

Một dự án bật được nhiều agent cùng lúc; các bộ file nằm cạnh nhau, dùng chung `AGENTS.md`, `charter.lock` ghi mọi agent đã bật.

Người khác clone dự án: `git clone --recurse-submodules …`, hoặc chạy `git submodule update --init` sau khi clone.

## 4. Cấu trúc repo `charter-kit`

```
charter-kit/
├── README.md                           # hướng dẫn dùng + giải thích mọi tài liệu (mục 15)
├── DESIGN.md                           # tài liệu này
├── CHANGELOG.md                        # thay đổi + nguồn góp ý + hướng dẫn migration theo version
├── backlog.md                          # góp ý từ các dự án đã chọn xử lý (kèm nguồn)
├── .gitignore                          # __pycache__/
├── manifest.toml                       # mã tài liệu (đường dẫn mặc định, bắt buộc, khuôn, mẫu), mẫu theo việc, mã mục rule, bí danh, deprecated của version này
├── rules/
│   ├── 00-index.md                     # bản đồ: việc gì → đọc rule / tài liệu nào
│   ├── 01-architecture.md
│   ├── 02-repositories.md
│   ├── 03-requirements-and-specs.md
│   ├── 04-environments.md
│   ├── 05-release.md
│   ├── 06-operations.md
│   ├── 07-workflow.md
│   ├── 08-access-and-safety.md
│   ├── 09-git-and-pr.md
│   ├── 10-documentation.md
│   └── 11-reporting.md
├── agents/
│   ├── orchestrator.md                 # điều phối (agent chính)
│   ├── spec-writer.md
│   ├── planner.md
│   ├── implementer.md
│   ├── reviewer.md
│   └── tester.md
├── templates/                          # phản chiếu cây repo tài liệu của dự án (mục 5): tài liệu đứng một mình ở thư mục cha, loại nhiều file ở thư mục tương ứng
│   ├── docs/                           # mẫu tài liệu trong docs/ (khuôn cứng hoặc khuôn mở — mục 7.11)
│   │   ├── requirements/requirement.md
│   │   ├── specs/spec.md
│   │   ├── contracts/                  # service.md, errors.md
│   │   ├── repositories/repo.md
│   │   ├── releases/release-note.md
│   │   └── architecture.md, development.md, deployment.md, release.md, operations.md, glossary.md
│   ├── task-phases/
│   │   ├── backlog.md, decisions.md
│   │   └── phase/                      # phase, file mốc (milestone), checkpoint, test, summary
│   ├── access.md, access.local.md
│   └── AGENTS.md                       # khuôn điểm vào chung (init sinh, sync cập nhật)
├── adapters/                           # khuôn file mỏng theo định dạng từng agent
│   ├── claude/                         # → CLAUDE.md, .claude/agents/*.md (frontmatter), .claude/settings.json
│   └── gemini/                         # → GEMINI.md, .gemini/
└── bin/
    ├── charter                         # CLI (bash: kiểm Python, gọi charter.py)
    └── charter.py                      # phần Python của CLI (thư viện chuẩn)
```

## 5. Cấu trúc dự án sau khi cài

```
<du-an>/
├── .charter/                           # submodule ghim tag — KHÔNG sửa
├── charter.toml                      # version kit, mã tài liệu → đường dẫn, repo code, ngôn ngữ, script trung tâm
├── charter.lock                        # file do kit sinh + hash, agent đã bật
├── AGENTS.md                           # điểm vào chung mọi agent (init sinh) — KHÔNG sửa tay
├── CLAUDE.md · .claude/                # charter agent claude — file mỏng, KHÔNG sửa tay
├── GEMINI.md · .gemini/                # charter agent gemini (nếu dùng) — file mỏng
├── access.md                           # ma trận quyền, host, tài khoản dùng cho việc gì (không có giá trị bí mật)
├── access.local.md                     # mật khẩu, key, token (gitignore)
├── docs/
│   ├── requirements/
│   │   ├── README.md                   # mục lục (charter index sinh)
│   │   └── REQ-0001-<slug>.md          # [duyệt]
│   ├── specs/
│   │   ├── README.md                   # mục lục (charter index sinh)
│   │   └── SPEC-0001-<slug>.md         # [duyệt]
│   ├── prototypes/SPEC-0001-<slug>/   # tùy chọn — khi spec có giao diện
│   ├── contracts/
│   │   ├── <service>.md                # [sống]
│   │   └── errors.md                   # [sống]
│   ├── architecture.md                 # [sống]
│   ├── repositories/<repo>.md          # [sống]
│   ├── development.md                  # [sống]
│   ├── deployment.md                   # [sống]
│   ├── release.md                      # [sống]
│   ├── releases/<version>.md           # [duyệt] tùy chọn — tạo ở lần phát hành đầu
│   ├── operations.md                   # [sống]
│   └── glossary.md                     # [sống]
├── task-phases/
│   ├── README.md                       # mục lục phase + ràng buộc đang hiệu lực (charter index sinh)
│   ├── backlog.md                      # [sống]
│   ├── decisions.md                    # [sống, chỉ ghi thêm]
│   └── phase-01/
│       ├── phase.md                    # [duyệt] kế hoạch (planner)
│       ├── m1-<slug>.md                # [nhật ký] file mốc — tạo khi mốc bắt đầu
│       ├── cp-01-1-<slug>.md           # [duyệt] checkpoint kỹ thuật — chỉ khi cần (tùy chọn)
│       ├── test.md                     # kết quả kiểm thử cuối phase
│       └── summary.md                  # [duyệt]
├── tests/                              # bộ hồi quy (tùy chọn, nếu đặt ở repo tài liệu)
└── src/                                # repo code (gitignore)
```

## 6. Quy trình làm việc

### 6.1. Các bước và cổng duyệt

| # | Bước | Vai trò | Tài liệu sinh / cập nhật | Chủ dự án |
|---|---|---|---|---|
| 1 | Nhận yêu cầu | `orchestrator` | Chuyển nguyên văn cho `spec-writer` ghi `REQ-<NNNN>` | — |
| 2 | Đặc tả | `spec-writer` | `SPEC-<NNNN>` (+ prototype, *Contract đề xuất*), thuật ngữ mới; bảng đối chiếu trong REQ | ⛔ duyệt spec |
| 3 | Lên kế hoạch | `planner` | `phase.md`: spec nào, DoD đo được, danh sách mốc M1..Mk | ⛔ duyệt phase |
| 4 | Triển khai từng mốc | `implementer` | Code trên nhánh của mốc; file mốc; `contracts/` và tài liệu sống; checkpoint khi cần chọn phương án kỹ thuật; **kiểm thử local** (tầng 1) | ⛔ duyệt checkpoint (nếu có) |
| 5 | Review | `reviewer` | Đối chiếu diff với SPEC, mốc, checkpoint, quy ước, quyền sở hữu tài liệu; kiểm tầng 1 đã chạy đủ ca → ghi *Kết quả review*; chưa sạch thì trả về | — |
| 6 | PR | `orchestrator` | PR ở mỗi repo bị đổi (gồm repo tài liệu) | ⛔ approve + merge |
| 6b | Kiểm trên dev | `tester` | Sau khi CD deploy: **kiểm mốc trên dev** (tầng 2) → mục *Kiểm trên dev* trong file mốc | — |
| 7 | Kiểm thử phase | `tester` | `test.md`: hồi quy + mọi ca DoD + đối chiếu REQ (tầng 3) | — |
| 8 | Tổng kết | `planner` | `summary.md` (kèm danh sách SPEC → `Hiện hành`, REQ → `Hoàn thành` để `spec-writer` chuyển); cập nhật Backlog; phase → *Hoàn thành* | ⛔ duyệt tổng kết |

- Bước 4 → 6b lặp lại cho từng mốc; các mốc có thể làm song song khi PR trước chưa merge (mục 6.8). Phase chỉ sang bước 7 khi mọi mốc đã `Đã kiểm trên dev` (hoặc `Hoãn`); `orchestrator` xét điều kiện này trên nhánh `phase-<NN>/dev` (mục 11).
- Mọi vấn đề phát sinh ở bất kỳ bước nào đều đi qua `orchestrator` để phân loại và định tuyến (mục 6.4 – 6.7). Không vai trò nào tự chuyển việc cho vai trò khác.
- Trạng thái mốc: `Chưa làm` → `Đang làm` ⇄ `Chờ làm rõ` → `Chờ PR` → `Đã merge` → `Đã kiểm trên dev` | `Hoãn`. Mốc còn vấn đề chưa đóng (mục *Vấn đề* trong file mốc) thì không lên được `Đã kiểm trên dev`.

### 6.2. Ba tầng kiểm thử

| Tầng | Khi nào | Vai trò | Nội dung | Ghi ở |
|---|---|---|---|---|
| **1. Local** | Bước 4, trước review | `implementer` | Build, lint, unit test; chạy app ở local, kiểm từng ca theo DoD của mốc, kể cả luồng E2E (không bỏ qua với lý do "đã có unit test") | *Kiểm thử local* trong file mốc + mục *Kiểm thử đã chạy* trong PR |
| **2. Dev theo mốc** | Bước 6b, sau khi merge và CD deploy | `tester` | Kiểm nhanh sức khỏe hệ thống + các ca của mốc trên dev + các luồng bị ảnh hưởng (cột *Dùng ở* của contract) | *Kiểm trên dev* trong file mốc |
| **3. Dev cuối phase** | Bước 7 | `tester` | Bộ hồi quy đầy đủ + mọi ca DoD + đối chiếu REQ | `test.md` |

- Mốc chỉ đổi tài liệu, không có gì để chạy: bỏ tầng 2, ghi lý do trong file mốc.
- **Điều kiện bắt đầu tầng 2.** `orchestrator` chỉ giao `tester` kiểm trên dev khi xác nhận đủ ba điều:
  1. PR của mốc đã merge (mọi repo liên quan);
  2. workflow CI/CD của lần merge đó đã chạy xong và thành công;
  3. dev đang chạy đúng commit vừa merge, kiểm theo cách dự án khai báo trong `deployment.md` (endpoint trả phiên bản, tag image, thời điểm khởi động container…).

  Thiếu điều nào thì chờ hoặc báo chủ dự án; không kiểm trên bản cũ.
- **Biết PR đã merge.** Chủ dự án báo thì chuyển bước ngay, nhưng `orchestrator` không phụ thuộc vào việc được báo: nó tự kiểm trạng thái PR và CI/CD (ví dụ `gh pr view`, `gh run list`) ở đầu mỗi phiên, khi chủ dự án bảo "tiếp tục", và trước khi giao mốc sau hay bắt đầu tầng 2. Môi trường agent có cơ chế tự báo khi PR merge / CI lỗi thì dùng thêm, nhưng kit không phụ thuộc vào nó.
- Quyền khi kiểm thử theo `access.md`: local làm thoải mái; môi trường dùng chung chỉ thao tác qua app / API.

### 6.3. Thứ tự tài liệu

```
REQ (yêu cầu) → SPEC (làm gì) → PHASE (làm khi nào, chia ra sao) → mốc (+ CP khi cần chọn phương án kỹ thuật) → code + PR → kiểm trên dev → TEST → SUMMARY
```

- Một REQ tách thành nhiều SPEC. Một SPEC có thể được nhiều REQ sửa về sau.
- Một PHASE làm một hoặc nhiều SPEC. Một SPEC có thể trải qua nhiều PHASE. Có phase không có spec mới (trả nợ kỹ thuật, phạm vi lấy từ Backlog).
- **Tạo** SPEC luôn xuất phát từ REQ / Backlog, trước phase. **Cập nhật** SPEC có thể xảy ra trong phase, qua định tuyến của `orchestrator`.

### 6.4. Vai trò điều phối (`orchestrator`)

Agent chính (phiên làm việc với chủ dự án) **luôn** đóng vai điều phối, theo `.charter/agents/orchestrator.md`.

| Làm | Không làm |
|---|---|
| Nhận mọi đầu vào: yêu cầu, phản hồi duyệt, kết quả CI/CD, vấn đề do các vai trò báo, góp ý của chủ dự án | Tự sửa code hay tài liệu của vai trò nào |
| **Phân loại** vấn đề bằng đối chiếu tài liệu, **định tuyến** tới đúng vai trò theo đúng thứ tự | Quyết thay một vai trò (ví dụ tự kết luận spec sai) |
| Giữ cổng duyệt: không chuyển bước khi cổng chưa duyệt | Bỏ qua cổng, kể cả với lỗi nhỏ |
| Theo dõi trạng thái mốc / phase, tự kiểm PR đã merge và CD đã deploy (mục 6.2), mở PR, báo cáo | Đoán khi thiếu thông tin hoặc quyền: hỏi chủ dự án |
| Ghi mục **Vấn đề** trong file mốc và trong `test.md` | — |

Với agent không có cơ chế sub-agent, các vai trò thành **chế độ làm việc** mà agent chính tự chuyển, vẫn theo đúng file vai trò và quyền sở hữu tài liệu.

**Theo dõi vấn đề.** Mỗi vấn đề có mã `ISS-<NN>-<k>`. Chỉ `orchestrator` cấp mã, lúc thêm dòng vào mục **Vấn đề**. Vấn đề đi qua hai chỗ:

| Ghi gì | Ai ghi | Ở đâu |
|---|---|---|
| **Bằng chứng**: lỗi gì, tái hiện thế nào, mong đợi / thực tế | Vai trò phát hiện | Mục của chính nó: *Vướng mắc* (`implementer`), *Kết quả review* (`reviewer`), *Kiểm trên dev* (`tester`), *Lỗi phát hiện* (`tester`, trong `test.md`); không ghi mã ISS |
| **Điều phối**: mã ISS, phân loại, chuỗi vai trò, trạng thái | `orchestrator` | Mục **Vấn đề** của file mốc; vấn đề không thuộc mốc nào (kiểm thử cuối phase) ở mục **Vấn đề** trong `test.md` |

```markdown
## Kiểm trên dev                      ← tester
| Ca | Kết quả | Ghi chú |
|---|---|---|
| Hết giờ lượt khi đối thủ offline | ❌ | Mong đợi: đối thủ thua. Thực tế: trận treo. Log: … |

## Vấn đề                            ← orchestrator
| Mã | Nguồn | Mô tả | Mức | Phân loại | Chuỗi vai trò | Trạng thái |
|---|---|---|---|---|---|---|
| ISS-04-3 | Kiểm trên dev · Hết giờ lượt khi đối thủ offline | Hết giờ lượt không xử thua khi đối thủ offline | Lớn | Spec thiếu (câu 4) | spec-writer → planner → implementer → reviewer → PR → tester | Đang ở spec-writer |
```

- Cột **Nguồn** trỏ về bằng chứng: tên mục + tên ca / dòng. `orchestrator` không sửa mục của vai trò khác.
- Mỗi khi vấn đề sang bước kế tiếp, `orchestrator` chỉ sửa cột **Trạng thái**: `Mới` → `Đang ở <vai trò>` → `Chờ duyệt` → `Chờ PR` → `Đã sửa` → `Đã kiểm` | `Chuyển Backlog` | `Không phải lỗi`.
- Không có file sổ điều phối riêng; `charter index` gom mọi ISS chưa đóng của phase vào `task-phases/README.md`.

### 6.5. Nguyên tắc định tuyến

1. **Đối chiếu trước, sửa sau.** Không giao thẳng cho `implementer`. Trước hết xác định hành vi thực tế lệch với **tài liệu nào**.
2. **Thứ tự cố định, không đảo ngược:**
   ```
   spec-writer → planner → implementer (checkpoint nếu cần) → implementer (code) → reviewer → PR → tester
   ```
   Bỏ qua được bước không bị ảnh hưởng, nhưng không đi ngược. Ví dụ không sửa code trước rồi sửa spec cho khớp.
3. **Mỗi bước có tài liệu thay đổi thì có cổng duyệt của bước đó.**
4. **Một vấn đề một chuỗi.** Nhiều vấn đề cùng lúc thì xếp hàng theo mức độ: **Chặn > Lớn > Nhỏ**.
5. **Vai trò phát hiện chỉ báo, không tự sửa** phần ngoài quyền. Nó ghi bằng chứng vào chỗ của mình (*Vướng mắc*, *Kết quả review*, *Kiểm trên dev*, *Lỗi phát hiện*) rồi trả về `orchestrator`.

### 6.6. Cây phân loại

`orchestrator` lấy bằng chứng từ vai trò phát hiện (log, bước tái hiện, mong đợi / thực tế) rồi trả lời lần lượt:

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
| 9 | Vấn đề do luật / mẫu của kit (thiếu, không hợp lý, mơ hồ, mâu thuẫn, thừa)? | **Quy trình** (nhãn thêm, không thay kết luận 1–8) | Vẫn xử lý cho dự án theo câu 1–8 (hoặc theo cách hợp lý nhất khi luật vướng, ghi rõ lý do); dòng ISS gắn nhãn **Quy trình** + loại góp ý để gom cuối phase (mục 13.2). Không ai trong dự án sửa `.charter/` |

Mức độ:
- **Chặn:** dev hỏng, mất dữ liệu, chặn mọi việc khác. Ưu tiên trước; có thể đề xuất revert PR, và revert cũng là một PR chủ dự án duyệt.
- **Lớn:** phải đổi spec hoặc kế hoạch.
- **Nhỏ:** code sai spec, sửa trong phạm vi mốc.

**Khi nào gắn nhãn Quy trình (câu 9)**

| Tình huống | Kết luận |
|---|---|
| Kit **không có** luật / mục mẫu cho việc này | + **Quy trình** (thiếu luật) |
| Kit **có** luật / mục mẫu, nhưng vai trò làm sót | **Không** gắn: lỗi khi làm, không phải lỗi kit |
| Kit có luật, vai trò làm đúng theo luật mà vẫn sót / hiểu sai | + **Quy trình** (mơ hồ / chưa đủ) |
| Cùng một kiểu sót **lặp lại** qua nhiều tài liệu / phase dù kit đã có luật | + **Quy trình** (mơ hồ): cách viết luật có vấn đề |

Một lần làm sót chưa phải bằng chứng luật mơ hồ (N8).

### 6.7. Danh mục tình huống

| Giai đoạn | Tình huống | Xử lý |
|---|---|---|
| **Yêu cầu / spec** | Yêu cầu mơ hồ | `spec-writer` soạn câu hỏi → `orchestrator` hỏi chủ dự án; không đoán |
| | Yêu cầu mới mâu thuẫn spec hiện hành | `spec-writer` nêu mâu thuẫn + phương án → chủ dự án quyết → sửa spec |
| | Yêu cầu mới giữa phase | REQ mới → `spec-writer` → `planner` đề xuất: thêm vào phase hiện tại (duyệt lại phase) hay phase sau / Backlog |
| **Duyệt** | Chủ dự án từ chối / góp ý spec, phase, checkpoint, tổng kết | Về đúng chủ tài liệu, sửa, duyệt lại |
| | Chủ dự án góp ý trong PR | `orchestrator` phân loại góp ý theo cây 6.6 (có thể là code sai hoặc spec cần đổi) |
| **Triển khai** | Vướng mắc khi code / kiểm thử local | `implementer` ghi *Vướng mắc*, mốc → `Chờ làm rõ`, dừng trên nhánh (chưa PR) → phân loại → sau khi tài liệu được duyệt, `implementer` tiếp tục trên cùng nhánh, chạy lại tầng 1 cho cả phần cũ bị ảnh hưởng |
| | Thiếu quyền / thông tin (secret, server) | Về `orchestrator` → hỏi chủ dự án |
| | Cần sửa thư viện dùng chung trước | `planner` sắp lại thứ tự mốc / thứ tự merge (thư viện → service → tài liệu) |
| **Review** | Diff lệch kế hoạch hoặc quy ước; thiếu ca tầng 1 | Trả `implementer` |
| | Review phát hiện spec có lỗ hổng | Câu 4 → `spec-writer` |
| | Vai trò sửa file ngoài quyền | Trả lại, hoàn tác phần đó, chuyển đúng chủ |
| **PR / CI / CD** | CI đỏ | `implementer` |
| | CD lỗi, deploy không lên | Câu 1 → `implementer`; cần thao tác server thì hỏi chủ dự án |
| **Kiểm trên dev** | Lỗi khi kiểm mốc | Cây 6.6, chuỗi theo kết quả |
| | Mốc mới làm hỏng luồng của mốc cũ | Tìm mốc gây ra; sửa trong mốc hiện tại; `tester` kiểm lại luồng bị ảnh hưởng (cột *Dùng ở*) |
| | Lỗi chặn trên dev | Đề xuất revert PR ⛔, rồi xử lý như lỗi thường |
| | Dữ liệu test làm bẩn môi trường dùng chung | `tester` dọn qua app / API theo `access.md`; không dọn được thì báo → `planner` ghi Backlog |
| | Test đạt nhưng chủ dự án dùng thử thấy không như mong muốn | Câu 5 |
| **Spec đổi khi đã có mốc merge** | Thay đổi chạm phần đã làm | Theo mục 6.8: mốc chưa đóng thì mở rộng mốc đó, mốc đã đóng thì `planner` thêm mốc mới ⛔ → `tester` kiểm lại phần cũ |
| **Cuối phase** | Kiểm thử cuối còn lỗi | Mốc mới (mục 6.8), phase quay từ *Kiểm thử* về *Đang làm*; hoặc chuyển Backlog khi chủ dự án chấp thuận. DoD chưa đạt thì phase **không** được *Hoàn thành*; sau khi mốc mới đóng, chạy lại tầng 3 |
| **Gộp merge** | Chủ dự án chưa muốn merge PR, muốn làm tiếp mốc sau | Theo mục 6.8: mốc giữ `Chờ PR`, mốc sau bắt đầu ngay (nhánh từ nền hoặc xếp chồng) |
| **Quy trình** | Luật của kit làm vướng, mâu thuẫn, hoặc không có đường xử lý | Câu 9: xử lý cho dự án, gắn nhãn *Quy trình*; luật thiếu đường xử lý thì hỏi chủ dự án. Không sửa `.charter/` |
| **An toàn** | Lộ secret; thao tác trên prod ở ô *Cấm*, ở ô *Phải hỏi* mà chủ dự án chưa đồng ý, hoặc phát hiện đang chạm nhầm prod (ví dụ cấu hình trỏ sai) | **Dừng mọi việc**, báo chủ dự án ngay |
| **Xung đột vai trò** | Hai vai trò cùng cần sửa một tài liệu | Chỉ chủ tài liệu sửa; các yêu cầu xếp hàng, làm lần lượt |

### 6.8. Mốc đã đóng và làm song song giữa các mốc

**Lỗi chạm vào một mốc: mở rộng hay tạo mốc mới.** Tiêu chí là mốc đó **đã đóng chưa**, không phải mốc đó là mốc cuối hay không.

| Tình huống | Xử lý |
|---|---|
| Mốc **chưa** `Đã kiểm trên dev` (ISS phát hiện khi kiểm chính mốc đó) | **Mở rộng mốc đó**: `planner` thêm ca vào DoD của mốc ⛔; sửa trên nhánh `phase-<NN>/m<k>-fix-<slug>` nếu nhánh cũ đã merge |
| Mốc **đã** `Đã kiểm trên dev` (mốc giữa hay mốc cuối đều vậy) | **Mốc mới** (ví dụ *M4: Xử lý …*) ⛔. Mốc đã đóng không mở lại, vì đã có PR và kết quả kiểm thử riêng |
| ISS phát hiện ở kiểm thử cuối phase (tầng 3) | Mốc mới ⛔; phase quay từ *Kiểm thử* về *Đang làm*; ISS ghi trong `test.md`; mốc mới đóng xong thì chạy lại tầng 3 |

**Làm song song giữa các mốc.** Quy trình chỉ bắt buộc thứ tự **bên trong một mốc** (triển khai → review → PR → merge → kiểm trên dev) và các cổng duyệt. Giữa các mốc không bắt buộc tuần tự:

- Mốc đang `Chờ PR` (PR đã mở, chủ dự án chưa merge) thì `orchestrator` vẫn giao được mốc sau.
- **Mốc sau không phụ thuộc code mốc trước:** nhánh tạo từ nhánh nền; các PR độc lập, merge theo thứ tự nào cũng được.
- **Mốc sau cần code mốc trước:** nhánh mốc sau tạo **từ nhánh mốc trước** (PR xếp chồng); mô tả PR ghi *"merge sau PR của M<k>"*. PR trước phải sửa theo góp ý thì `implementer` cập nhật nhánh mốc sau theo.
- **Kiểm trên dev** (tầng 2) chỉ làm sau khi merge: các mốc merge cùng lúc thì kiểm cùng đợt, nhưng kết quả vẫn ghi riêng vào file từng mốc.
- Kiểm thử cuối phase chỉ bắt đầu khi mọi mốc đã merge và `Đã kiểm trên dev`.
- **Đánh đổi:** gộp càng nhiều mốc thì lỗi lộ ra ở tầng 2 càng muộn và càng khó xác định mốc gây ra; PR xếp chồng dễ xung đột khi PR trước phải sửa nhiều. Nên gộp các mốc nhỏ hoặc liên quan chặt; mốc lớn / rủi ro nên merge và kiểm riêng. `orchestrator` nêu rủi ro này khi chủ dự án chọn gộp.

## 7. Tài liệu

### 7.1. Hai loại

| Loại | Gồm | Đặc điểm |
|---|---|---|
| **Duyệt** | REQ, SPEC, phase, checkpoint, summary, ghi chú phát hành | Ghi một việc cụ thể, đi qua các trạng thái, chủ dự án duyệt. Có **bảng đầu** + mục **Lịch sử** |
| **Sống** | architecture, repositories, contracts, development, deployment, release, operations, glossary, backlog, decisions, access | Không có trạng thái; chỉ chứa **nội dung đã chốt**; cập nhật trong cùng thay đổi với việc chốt; không chép lịch sử thảo luận |

Mức ràng buộc cấu trúc (khuôn cứng hay khuôn mở) xem mục 7.11.

Ngoài ra có **nhật ký** (file mốc: ghi thêm, chia mục theo vai trò chủ), **kết quả** (`test.md`), **sinh** (mục lục `README.md`, `AGENTS.md`, file mỏng của agent, `charter.lock`) và **cấu hình** (`charter.toml`).

### 7.2. Mã định danh và tên file

| Loại | Mã | Tên file |
|---|---|---|
| Yêu cầu | `REQ-0001` | `docs/requirements/REQ-0001-<slug>.md` |
| Spec | `SPEC-0001` | `docs/specs/SPEC-0001-<slug>.md` |
| Phase | `PH-01` | `task-phases/phase-01/phase.md` |
| Mốc | `PH-01/M2` | `task-phases/phase-01/m2-<slug>.md` (file mốc) |
| Checkpoint | `CP-01-1` | `task-phases/phase-01/cp-01-1-<slug>.md` |
| Vấn đề | `ISS-01-3` | (một dòng trong mục *Vấn đề* của file mốc, hoặc của `test.md`) |
| Quyết định | `D-001` | (một dòng trong `decisions.md`) |
| Mục rule | `[WF-3c]` | (trong file rule) |

- Tên file **ASCII kebab-case**, có mã ở đầu; nội dung theo ngôn ngữ khai báo trong `charter.toml`. Không dùng dấu và khoảng trắng trong tên file, để link không bị mã hóa thành `%20`, `%E1…`.
- Mã định danh dùng để link chéo và nhắc tới trong chat, commit, PR.
- **Mã không bao giờ dùng lại**: REQ-3 đã hủy thì yêu cầu kế tiếp vẫn là REQ-4.

### 7.3. Bảng đầu tài liệu duyệt

Đặt ngay dưới tiêu đề, hai cột. Mọi loại đều có các dòng **Trạng thái**, **Tạo**, **Duyệt**, **Cập nhật**.

**REQ**

```markdown
# REQ-0003 — Game Caro có cược PXC

| | |
|---|---|
| **Trạng thái** | Đã phủ đủ |
| **Tạo** | 2026-12-08 · chủ dự án |
| **Duyệt** | 2026-12-09 · REQ-0003 — duyệt bảng đối chiếu |
| **Cập nhật** | 2026-12-09 · REQ-0003 — tách 4 spec |
| **Spec** | SPEC-0004, SPEC-0005, SPEC-0006, SPEC-0008 |
| **Liên quan** | — |
```

Thân: *Nguyên văn yêu cầu* (giữ nguyên lời chủ dự án) → *Bổ sung `<ngày>`* (nếu có, cũng là nguyên văn) → *Đối chiếu* (ý trong yêu cầu | spec / mục | trạng thái) → *Lịch sử*. Dòng **Liên quan** ở bảng đầu ghi `REQ-x` khi là mở rộng lớn từ REQ cũ.
Trạng thái:

```
Đang phân tích → Đã tách spec → Đã phủ đủ → Hoàn thành
                     └──────────────┴─────► Hủy | Trùng với REQ-x
```

- `Đã phủ đủ`: mọi ý đã có spec phủ. `Hoàn thành`: mọi spec của REQ đã `Hiện hành` và các phase làm chúng đã `Hoàn thành`. Lúc tổng kết phase, `planner` liệt kê SPEC / REQ cần chuyển trạng thái trong `summary.md`, `orchestrator` định tuyến, `spec-writer` chuyển; không chuyển theo từng mốc.
- REQ không ghi tay danh sách phase (tránh trùng dòng *Triển khai ở* của SPEC). `charter index` suy ra REQ → SPEC → phase và hiện trong mục lục, ví dụ `REQ-0003 · PH-01, PH-02, PH-03 · Hoàn thành`. Một REQ có thể trải qua nhiều phase; một phase có thể phục vụ nhiều REQ.

Yêu cầu nhỏ chỉ ra một spec thì REQ được viết ngắn: bảng đầu + *Nguyên văn*, bỏ bảng *Đối chiếu* (dòng **Spec** đã đủ).

**REQ mới hay Bổ sung vào REQ cũ**

| Loại yêu cầu | Xử lý |
|---|---|
| **Yêu cầu mới**: đứng riêng được, không cần REQ cũ để hiểu | Tạo REQ mới |
| **Thay đổi / làm rõ một điểm của REQ cũ** | Không tạo REQ mới: thêm mục **Bổ sung `<ngày>`** (nguyên văn lời chủ dự án) vào REQ cũ; ý cũ bị đổi trong *Đối chiếu* đánh dấu *Đổi theo Bổ sung `<ngày>`*, ý mới thêm dòng; REQ về `Đang phân tích`; thêm dòng Lịch sử |
| **Mở rộng lớn dựa trên REQ cũ** | Tạo REQ mới, ghi *Liên quan: REQ-x* |

Tiêu chí nhanh: bỏ REQ cũ đi mà yêu cầu vẫn hiểu được → REQ mới; chỉ có nghĩa khi đặt cạnh REQ cũ → Bổ sung. Yêu cầu đến khi phase đang chạy vẫn đi theo định tuyến ở mục 6.7 (`spec-writer` → `planner` quyết định: thêm mốc sửa phần đã làm, sửa mốc chưa làm, hay để phase sau / Backlog).

**Hủy yêu cầu**

| Tình huống | Xử lý |
|---|---|
| Hủy cả REQ, chưa làm gì | REQ → `Hủy` kèm lý do; SPEC liên quan chưa triển khai → `Hủy`; `planner` bỏ mốc liên quan (duyệt lại phase) |
| Hủy một ý | Dòng đó trong *Đối chiếu* → `Bỏ` kèm lý do |
| Hủy phần đã làm | Là yêu cầu **gỡ tính năng**: Bổ sung hoặc REQ mới "Gỡ …" → SPEC `Ngừng dùng` → `planner` thêm mốc gỡ code → kiểm thử như thường; không để code thừa |
| Tạo nhầm / trùng | `Hủy` hoặc `Trùng với REQ-x`, kèm một dòng lý do |

**SPEC**

```markdown
# SPEC-0005 — Caro: diễn biến trận đấu

| | |
|---|---|
| **Vấn đề** | Luật chơi, lượt, kết thúc trận, kết nối lại |
| **Trạng thái** | Hiện hành |
| **Tạo** | 2026-12-10 · REQ-0003 |
| **Duyệt** | 2026-12-23 · PH-03/M3 — duyệt sửa mục 3, 5, 8 |
| **Cập nhật** | 2026-12-23 · PH-03/M3 — thêm opponent_online, match.rated |
| **Triển khai ở** | PH-01, PH-02, PH-03 |
| **Repo** | `caro-game-service`, `caro-game-ui` |
| **Liên quan** | Prototype `prototypes/SPEC-0005-caro-gameplay/` · SPEC-0004 |
```

Thân: Bối cảnh → Thuật ngữ → Quy tắc nghiệp vụ → Luồng (chỉ **tên** endpoint / event, link tới contract) → Contract đề xuất → Ngoài phạm vi → Lịch sử.
Trạng thái: `Nháp` → `Chờ duyệt` → `Đã duyệt` → `Hiện hành` (đã lên dev; đặt lúc tổng kết phase) → `Ngừng dùng` (kèm spec thay thế).

**Phase**

```markdown
# PH-03 — Trả nợ kỹ thuật, vận hành và tài liệu

| | |
|---|---|
| **Mục tiêu** | Trả nợ tích lũy Phase 1–2 trước khi làm game mới |
| **Spec** | SPEC-0005 (sửa) |
| **Trạng thái** | Hoàn thành |
| **Tạo** | 2026-12-22 · Backlog |
| **Duyệt** | 2026-12-22 · PH-03 — duyệt phạm vi + DoD |
| **Cập nhật** | 2026-12-24 · PH-03 — kiểm thử 52/52, tổng kết |
| **Kết quả** | test.md · summary.md |

| Mốc | Nội dung | Spec / mục | DoD của mốc | File |
|---|---|---|---|---|
| M1 | Quy trình và tài liệu nền | — | D12, D15 | m1-process-docs.md |
| M2 | Bộ kiểm thử hồi quy | — | D14 | m2-regression.md |
| M3 | Nợ kỹ thuật Caro | SPEC-0005 §3, §5 | D2–D5 | m3-caro-debt.md |
```

Thân: Mục tiêu → Definition of Done (đo được) → Phạm vi → Mốc → Ngoài phạm vi → Lịch sử.
Trạng thái phase: `Nháp` → `Chờ duyệt` → `Đang làm` → `Kiểm thử` → `Hoàn thành` | `Hủy`. Chỉ **Hoàn thành** khi kiểm thử đạt hết và tổng kết đã duyệt.

`phase.md` là **kế hoạch**: mỗi mốc làm gì, spec / mục, DoD của mốc, thứ tự / phụ thuộc. Không có cột trạng thái thực hiện; trạng thái nằm ở bảng đầu từng file mốc, `charter index` gom lại trong `task-phases/README.md`. Nhờ vậy `planner` không phải sửa `phase.md` mỗi khi một mốc đổi trạng thái.

- **File mốc tạo khi mốc bắt đầu:** `orchestrator` giao mốc → `implementer` tạo `m<k>-<slug>.md` từ mẫu (trạng thái `Đang làm`) và nhánh `phase-<NN>/m<k>-<slug>`. Mốc chưa bắt đầu thì chưa có file; `charter index` hiện `Chưa làm`.
- File mốc **không chép kế hoạch**: link về mốc trong `phase.md`, chỉ ghi những gì thật sự diễn ra. Chỉ có những mục thực sự phát sinh; mục trống thì không ghi.
- **Hoãn / bỏ mốc** là thay đổi kế hoạch: `planner` đánh dấu *Hoãn* kèm lý do trong `phase.md`, chủ dự án duyệt lại.
- **Kế hoạch của mốc cần đổi giữa chừng** (thêm DoD, tách mốc): `implementer` ghi *Vướng mắc*, `orchestrator` chuyển cho `planner` sửa `phase.md`.

**File mốc** (nhật ký, chia mục theo vai trò chủ)

```markdown
# PH-03/M3 — Nợ kỹ thuật Caro

| | |
|---|---|
| **Trạng thái** | Đã kiểm trên dev |
| **Spec / DoD** | SPEC-0005 §3, §5 · D2–D5 |
| **Nhánh** | `phase-03/m3-caro-debt` |
| **PR** | caro-game-service#…, caro-game-ui#…, docs#… |
| **Checkpoint** | — |
| **Vấn đề** | ISS-03-1 (đã kiểm) |
| **Cập nhật** | 2026-12-24 · PH-03/M3 — kiểm trên dev đạt |
```

| Mục | Chủ | Nội dung |
|---|---|---|
| Triển khai | `implementer` | Đối chiếu yêu cầu, quyết định nhỏ, tài liệu đã cập nhật |
| Vướng mắc | `implementer` | Vấn đề, bằng chứng, hướng đề xuất (không ghi mã ISS; `orchestrator` cấp mã ở mục *Vấn đề*) |
| Kiểm thử local | `implementer` | Ca đã chạy, kết quả (tầng 1) |
| Kết quả review | `reviewer` | Nhận xét, lần review, kết luận |
| Kiểm trên dev | `tester` | Ca đã chạy trên dev, kết quả (tầng 2) |
| Vấn đề | `orchestrator` | Phân loại, chuỗi vai trò, trạng thái từng ISS của mốc |
| Lịch sử | vai trò thay đổi trạng thái | Mỗi lần đổi trạng thái một dòng |

**Checkpoint**

```markdown
# CP-03-1 — Thiết kế bộ kiểm thử hồi quy

| | |
|---|---|
| **Mục tiêu** | Chọn nơi đặt, công cụ, cách đọc key cho bộ hồi quy |
| **Cho mốc** | PH-03/M2 |
| **Trạng thái** | Đã duyệt |
| **Tạo** | 2026-12-23 · PH-03/M2 |
| **Duyệt** | 2026-12-23 · CP-03-1 — chọn phương án B |
| **Cập nhật** | 2026-12-23 · CP-03-1 — bản đầu |
| **Quyết định sinh ra** | D-045, D-046 |
```

Thân: Bối cảnh → Phương án (so sánh) → Đề xuất → Thiết kế chi tiết → Ảnh hưởng (repo, hạ tầng, tài liệu) → Kết quả duyệt → (Điều chỉnh sau duyệt) → Lịch sử.
Trạng thái: `Nháp` → `Chờ duyệt` → `Đã duyệt` | `Từ chối` | `Hoãn` (kèm lý do) | `Thay bởi CP-…`.

Checkpoint **chỉ dùng để chọn phương án kỹ thuật** cho một mốc khi nghiệp vụ không đổi. Chủ là `implementer`. Đổi nghiệp vụ đi vào SPEC (`spec-writer`), đổi phạm vi đi vào `phase.md` (`planner`), không qua checkpoint.

**Kiểm thử và tổng kết**

```markdown
| | |
|---|---|
| **Phase** | PH-03 |
| **Ngày** | 2026-12-24 |
| **Kết quả** | 52/52 ✅ — 0 ❌ · 0 ⚠️ · 0 ⏭ |
| **Môi trường / phiên bản** | dev · <repo> `<sha>`, … |
```

- `test.md`: Phạm vi và cách test → Tổng hợp → Ca kiểm thử → Lỗi phát hiện (`tester`) → Vấn đề (`orchestrator`) → Dữ liệu test → Đối chiếu DoD và REQ.
- `summary.md`: DoD → Khác so với ban đầu → Lỗi phát hiện → Tồn đọng → **Góp ý cho quy trình** → SPEC / REQ cần chuyển trạng thái → Việc của chủ dự án. Bảng đầu như `test.md` nhưng bỏ dòng **Ngày** (trùng **Tạo**), thêm **Trạng thái**, **Tạo**, **Duyệt**, **Cập nhật** và mục *Lịch sử* như mọi tài liệu duyệt. Trạng thái: `Nháp` → `Chờ duyệt` → `Đã duyệt`.

**Ghi chú phát hành** (`releases/<version>.md`, tùy chọn; mục 05-release)

Bảng đầu chung (Trạng thái, Tạo, Duyệt, Cập nhật). Thân: *Bộ phiên bản* (bảng Repo | Phiên bản / sha) → *Nội dung* (REQ / SPEC / phase có trong lần phát hành) → *Thứ tự deploy và migration* → *Rollback* → *Lịch sử*. Mục không phát sinh thì không ghi.

### 7.4. Dòng Cập nhật, Duyệt và mục Lịch sử

- Định dạng chung: `<ngày> · <nguồn> — <đổi gì / duyệt gì, tối đa một dòng>`. Nguồn là mã `REQ-`, `PH-<NN>/M<N>`, `CP-`, `D-`.
- Mỗi lần **nội dung** thay đổi (quy tắc, phạm vi, trạng thái, kết quả duyệt):
  1. thêm một dòng vào **Lịch sử** ở cuối tài liệu. Lịch sử **chỉ ghi thêm**, không sửa hay xóa dòng cũ;
  2. **ghi đè** dòng **Cập nhật** ở bảng đầu bằng đúng dòng đó.
- Sửa chính tả hay định dạng thì không ghi.

```markdown
## Lịch sử
| Ngày | Nguồn | Thay đổi | Duyệt |
|---|---|---|---|
| 2026-12-10 | REQ-0003 | Bản đầu | 2026-12-11 |
| 2026-12-21 | PH-02/M4 | Cược PXC trong trận | 2026-12-21 |
| 2026-12-23 | PH-03/M3 | Thêm opponent_online, match.rated | 2026-12-23 |
```

- **Cập nhật** = ngày + nguồn + thay đổi của dòng cuối Lịch sử.
- **Duyệt** = lần duyệt gần nhất. Nếu ô Duyệt của dòng cuối còn trống thì dòng **Duyệt** ở đầu vẫn giữ lần trước, và **Trạng thái** là `Chờ duyệt`.
- Tín hiệu đọc nhanh: **ngày Cập nhật mới hơn ngày Duyệt nghĩa là có phần chờ duyệt**; xem dòng cuối Lịch sử để biết phần đó là gì.

### 7.5. Sửa thân tài liệu duyệt

| Loại | Cách sửa thân |
|---|---|
| REQ | *Nguyên văn* không sửa; yêu cầu bổ sung thì thêm mục *Bổ sung <ngày>*. Bảng đối chiếu sửa tại chỗ |
| SPEC | **Ghi đè** cho đúng hiện tại; bản cũ xem bằng Lịch sử + `git log`. Sửa sau duyệt thì trạng thái về `Chờ duyệt` |
| Phase | Bảng mốc, DoD, phạm vi sửa tại chỗ; đổi DoD / phạm vi phải duyệt lại |
| File mốc | Mỗi vai trò **chỉ ghi thêm vào mục của mình**; bảng đầu do `implementer` cập nhật, trừ trạng thái `Đã kiểm trên dev` do `tester` đặt |
| Mục *Vấn đề* (file mốc, `test.md`) | `orchestrator` thêm dòng cho vấn đề mới; chỉ sửa cột Trạng thái / Chuỗi vai trò của dòng đã có |
| Checkpoint | Trước khi duyệt: sửa thoải mái. Sau khi duyệt: không sửa thiết kế; điều chỉnh nhỏ thì thêm mục *Điều chỉnh sau duyệt*, thay đổi lớn thì mở checkpoint mới |

**Không xóa tài liệu duyệt và nhật ký.** REQ, SPEC, phase, file mốc, checkpoint, summary không bao giờ bị xóa, chỉ đổi trạng thái (`Hủy`, `Ngừng dùng`, `Từ chối`, `Trùng với …`, `Thay bởi …`) kèm lý do. Lý do: mã của chúng đã được nhắc ở tài liệu khác, commit, PR; xóa làm hỏng link và mất dấu vết vì sao. `charter index` tách tài liệu đã hủy / ngừng xuống nhóm riêng cuối mục lục.

### 7.6. Nội dung đã chốt ghi vào đâu

| Nội dung đã chốt | Ghi vào |
|---|---|
| Thành phần hệ thống, routing, cách các service gọi nhau, xác thực, quy ước chung | `architecture.md` |
| Cấu trúc, bảng dữ liệu, cấu hình, biến môi trường, quy ước code của một repo | `repositories/<repo>.md` |
| API / event hiện hành của một service | `contracts/<service>.md` |
| Mã lỗi dùng chung | `contracts/errors.md` |
| Cách chạy local, công cụ dev | `development.md` |
| Server, môi trường, CI/CD, tên secret (không ghi giá trị), cron | `deployment.md` |
| Quy trình phát hành, thứ tự deploy, quy tắc migration | `release.md` |
| Thao tác quản trị, xử lý sự cố | `operations.md` |
| Thuật ngữ (vi / en / mã) | `glossary.md` |
| Quyền theo môi trường, host, tài khoản dùng cho việc gì | `access.md` (giá trị bí mật ở `access.local.md`) |
| Quy tắc nghiệp vụ | SPEC tương ứng |
| Lý do mọi quyết định | một dòng `D-` trong `decisions.md`, nguồn trỏ tới nơi có bối cảnh |
| Việc phát hiện mà chưa làm | `backlog.md` |

### 7.7. Contract

- **Theo service, viết bằng markdown có khuôn cố định.** `contracts/<service>.md` là nơi **duy nhất** định nghĩa chi tiết endpoint / event: request, response, trường, mã lỗi.
- Góc nhìn theo luồng nằm ở mục *Luồng* của SPEC, chỉ ghi tên endpoint / event kèm link.
- Mỗi endpoint / event có cột **Dùng ở** liệt kê các SPEC dùng nó. Trước khi sửa, agent biết luồng nào bị ảnh hưởng và cần test lại.
- Vòng đời:
  1. SPEC có *Contract đề xuất*, chỉ ghi phần thêm / đổi; duyệt cùng spec.
  2. Mốc triển khai xong → `implementer` chuyển phần đó vào `contracts/<service>.md`, mục trong SPEC rút lại thành danh sách tên kèm link.
  3. SPEC sau sửa API cũ → ghi phần đổi trong *Contract đề xuất*; triển khai xong thì cập nhật contract của service.
- Event dùng cùng dạng bảng với endpoint, cột đầu là **Event**.
- `repositories/<repo>.md` không ghi API.

```markdown
## Trận đấu
| Endpoint | Mô tả | Dùng ở |
|---|---|---|
| `GET /caro/v1/matches/:id` | Chi tiết trận (theo góc nhìn người xem) | SPEC-0005, SPEC-0007 |

### `GET /caro/v1/matches/:id`
| Trường | Kiểu | Mô tả |
|---|---|---|
| … | … | … |
Lỗi: `MATCH_NOT_FOUND` (404) — xem errors.md
```

### 7.8. Quyết định (`decisions.md`)

Không dùng file ADR riêng. Checkpoint (hoặc file mốc) giữ bối cảnh và phương án; `decisions.md` là mục lục, mỗi quyết định một dòng.

```markdown
| Mã | Ngày | Loại | Quyết định | Nguồn | Trạng thái |
|---|---|---|---|---|---|
| D-045 | 2026-12-23 | Quy trình | Bộ hồi quy thu gọn ~25 ca luồng chính | CP-03-1 | Hiệu lực |
| D-052 | 2026-12-23 | Phạm vi | Chưa deploy prod cho tới khi xong game mới | PH-03 | Hiệu lực |
| D-0xx | … | … | … | PH-04/M2 | Thay bởi D-0yy |
```

- **Loại** chọn trong danh sách cố định: Nghiệp vụ, Giao diện, Kiến trúc, Hạ tầng, Quy trình, Phạm vi.
- Không sửa nội dung quyết định cũ: thêm dòng mới, dòng cũ chuyển sang `Thay bởi D-<mới>`.
- **Ràng buộc riêng của dự án** (ví dụ "chưa deploy prod") là dòng loại *Phạm vi* / *Quy trình* còn *Hiệu lực*. `charter index` liệt kê các dòng này trong `task-phases/README.md` để agent đọc ở đầu mỗi phiên.

### 7.9. Luật chung và thông tin dự án

Kit không có thư mục "luật riêng của dự án". Thứ trông giống luật riêng thường là luật chung cộng thông tin dự án:

| Ví dụ | Luật (kit) | Thông tin (dự án) |
|---|---|---|
| Dev DB chỉ xem, sửa qua app / API | `08-access-and-safety`: dữ liệu môi trường dùng chung chỉ đọc, thay đổi qua luồng app | `access.md`: môi trường nào là dev / prod, host, cổng |
| Đổi cấu hình phải kiểm tra script trung tâm | `04-environments`: mọi thay đổi cấu hình đi qua script trung tâm | `charter.toml` / `deployment.md`: tên script |
| Chưa deploy prod tới khi xong game X | — | `decisions.md`: dòng D loại *Phạm vi*, *Hiệu lực* |

Phát hiện cách làm tốt hơn, áp dụng được cho mọi dự án thì sửa ở `charter-kit`, phát hành version mới. Không vá riêng trong một dự án.

### 7.10. Chủ sở hữu tài liệu

Mỗi tài liệu (hoặc mục trong tài liệu nhật ký) có **đúng một vai trò làm chủ**. Chỉ chủ được sửa; vai trò khác chỉ đọc hoặc đề xuất.

| Tài liệu / vùng | Chủ |
|---|---|
| REQ, SPEC, prototype, `glossary.md` | `spec-writer` |
| `phase.md`, `summary.md`, `backlog.md`, `release.md`, `releases/` | `planner` |
| Code trong `src/`, checkpoint, `contracts/`, `architecture.md`, `repositories/`, `development.md`, `deployment.md`, `operations.md`; file mốc (bảng đầu, *Triển khai*, *Vướng mắc*, *Kiểm thử local*) | `implementer` |
| *Kết quả review* trong file mốc | `reviewer` |
| `test.md` (trừ mục *Vấn đề*), `tests/` (bộ hồi quy), *Kiểm trên dev* trong file mốc | `tester` |
| Mục *Vấn đề* trong file mốc và trong `test.md` | `orchestrator` |
| `decisions.md` | Chỉ ghi thêm: vai trò làm chủ tài liệu nguồn ghi dòng của quyết định đó; không sửa dòng của vai trò khác |
| `access.md`, `access.local.md`, `charter.toml` | **Chủ dự án**; agent chỉ đề xuất |
| `AGENTS.md`, file mỏng của agent, mục lục `README.md`, `charter.lock` | **CLI `charter`**; không ai sửa tay |
| Đường dẫn ngoài tài liệu trong repo tài liệu (ví dụ `infrastructure/`, `scripts/`) | Dự án tự khai báo trong `[owners]` của `charter.toml` (Q17); kit không đưa vào khuôn vì không dự án nào cũng có |

- **`[owners]` của dự án:** bảng vai trò → danh sách đường dẫn (thư mục kết thúc bằng `/`, hoặc file), **cộng thêm** vào `[owners]` của manifest, không thay thế. `charter check` dùng phần gộp khi đối chiếu commit. Không được khai báo `.charter/`, `charter.toml`, `doc:access`, và không được chồng lên bất kỳ `doc:` nào theo đường dẫn cấu hình (khai báo nằm trong một doc, hoặc chứa một doc, ví dụ `docs/`).

- **Không phải chủ mà thấy cần sửa:** không sửa trực tiếp. Ghi đề xuất vào chỗ của mình (*Vướng mắc*, *Kết quả review*, *Kiểm trên dev*, *Lỗi phát hiện*) → `orchestrator` chuyển cho chủ. Ví dụ `tester` phát hiện việc ngoài phạm vi thì không tự thêm vào Backlog; `planner` ghi.
- **Kiểm soát:**
  - `reviewer` kiểm diff không có file nằm ngoài quyền của vai trò đã sửa;
  - commit ghi vai trò (mục 11) để `charter check` đối chiếu file thay đổi với quyền của vai trò;
  - về sau có thể thêm hook của agent (ví dụ hook của Claude) để chặn ghi vào file không thuộc vai trò.

### 7.11. Khuôn cứng và khuôn mở

Tài liệu nào cũng sinh từ mẫu trong `templates/`, nhưng mức ràng buộc cấu trúc khác nhau:

| Mức | Tài liệu | Quy định |
|---|---|---|
| **Khuôn cứng**: giống nhau ở mọi dự án | REQ, SPEC, phase, file mốc, checkpoint, `test.md`, `summary.md`, ghi chú phát hành, `contracts/<service>.md`, `contracts/errors.md`, `repositories/<repo>.md`, `decisions.md`, `backlog.md`, `glossary.md`, `access.md` | Giữ đúng bảng đầu, tên và thứ tự các mục của mẫu. Mục không phát sinh thì bỏ trống / không ghi, không thêm mục tự đặt ở cấp chính. `charter check` kiểm cấu trúc. Riêng `glossary.md` (Q18): mỗi bảng bắt đầu bằng ba cột `Tiếng Việt \| English \| Mã` đúng thứ tự, sau đó dự án được thêm cột (ví dụ Ghi chú, Spec); được chia mục `##` theo nhóm thuật ngữ |
| **Khuôn mở**: tùy công nghệ, hạ tầng của dự án | `architecture.md`, `development.md`, `deployment.md`, `release.md`, `operations.md` | Tên mục, thứ tự, cách trình bày do dự án tự quyết theo công nghệ (ví dụ dự án dùng Cloudflare Tunnel có mục dựng tunnel; dự án dùng Kubernetes có mục cluster, Helm…). Chỉ bắt buộc phủ **nội dung tối thiểu** bên dưới |

**Nội dung tối thiểu của tài liệu khuôn mở**

| Tài liệu | Phải trả lời được |
|---|---|
| `architecture.md` | Hệ thống gồm những thành phần nào (kèm sơ đồ); các thành phần giao tiếp thế nào; xác thực / phân quyền; dữ liệu lưu ở đâu; quy ước chung toàn hệ thống |
| `development.md` | Công cụ cần cài; lấy code (clone vào `src/`); chạy local; chạy test; dữ liệu / secret local lấy ở đâu |
| `deployment.md` | Các môi trường; hạ tầng và công cụ; CI/CD; **cách xác nhận phiên bản đang chạy trên từng môi trường**; tên secret và nơi lưu (không ghi giá trị); script trung tâm; dựng môi trường mới từ đầu; tác vụ định kỳ (nếu có) |
| `release.md` | Cách đánh phiên bản; thứ tự deploy; migration dữ liệu; rollback |
| `operations.md` | Thao tác quản trị thường gặp; xử lý sự cố đã biết |

- Mẫu khuôn mở trong kit chỉ gồm danh sách nội dung tối thiểu (dạng ghi chú gợi ý) và một ví dụ ngắn; người viết sắp xếp lại theo dự án.
- **Rules chỉ trỏ tới tài liệu khuôn mở ở cấp tài liệu** (`doc:deployment`), không trỏ tới tên mục cụ thể, vì tên mục mỗi dự án một khác. Agent tìm theo nội dung.
- **Ngôn ngữ mẫu:** tên mục và bảng đầu của mẫu cố định tiếng Việt ở mọi dự án; nội dung viết theo `language` trong `charter.toml`. `charter check` kiểm theo tên mục tiếng Việt. Khi có dự án dùng `en` thật thì thêm bộ mẫu `en` (ghi ở `backlog.md` của kit).
- `charter check` chỉ kiểm tài liệu khuôn mở có mặt, link không hỏng, không có secret. `reviewer` kiểm nội dung tối thiểu khi tài liệu đó thay đổi.

## 8. Rules

Mỗi rule viết trung lập (không gắn agent nào), trỏ tới tài liệu bằng mã dạng `doc:<mã>` (ví dụ `doc:architecture`), mỗi ý có mã cố định `[XX-nx]` (tiền tố của file, số mục, chữ cái của ý; ví dụ `[WF-3c]`) để tài liệu dự án link được. Danh sách mã `doc:` chuẩn gồm 17 mã, liệt kê ở `00-index` và trong ví dụ `charter.toml` (mục 12).

Luật viết bằng tiếng Việt. `language` trong `charter.toml` chỉ áp cho tài liệu dự án và commit.

Agent **đọc thẳng rules từ `.charter/rules/`**, không chép hay biến đổi. Đường dẫn thật của từng mã tra ở bảng *Mã tài liệu* trong `AGENTS.md` (sinh từ `charter.toml`).

| Rule | Tiền tố | Nội dung chính | Tài liệu tham chiếu |
|---|---|---|---|
| `00-index` | `IX` | Bản đồ: việc gì → rule / tài liệu nào; thứ tự đọc ở đầu phiên (index, ràng buộc *Hiệu lực*, phase đang chạy) | mọi mã |
| `01-architecture` | `AR` | Đọc kiến trúc trước khi sửa nhiều service; đổi kiến trúc phải qua checkpoint | `architecture` |
| `02-repositories` | `RP` | Repo code clone vào `src/`; làm việc từ gốc repo tài liệu; tạo repo mới (tài liệu repo, CI, convention); quy ước code | `repositories`, `charter.toml` |
| `03-requirements-and-specs` | `RS` | REQ, SPEC, prototype, contract, thuật ngữ; tách REQ thành SPEC; đối chiếu | `requirements`, `specs`, `prototypes`, `contracts`, `glossary` |
| `04-environments` | `EN` | Local / dev / prod; đổi cấu hình qua script trung tâm; nói rõ có cần thao tác server không | `development`, `deployment` |
| `05-release` | `RL` | Bộ phiên bản, thứ tự deploy, ghi chú phát hành | `release`, `releases` |
| `06-operations` | `OP` | Thao tác vận hành; ghi sự cố và cách xử lý | `operations` |
| `07-workflow` | `WF` | Các bước, cổng duyệt, ba tầng kiểm thử, trạng thái mốc; điều phối: nguyên tắc định tuyến, cây phân loại, danh mục tình huống; chủ sở hữu tài liệu; khi nào mở checkpoint, ghi quyết định | `phases`, `decisions`, `backlog` |
| `08-access-and-safety` | `AS` | Ma trận quyền; secret; hành động phải hỏi / cấm; xử lý khi gặp prod; `.charter/` và repo `charter-kit` cấm ghi | `access` |
| `09-git-and-pr` | `GP` | Nhánh theo mốc, commit, PR nhiều repo, không tự merge | `charter.toml` |
| `10-documentation` | `DC` | Hai loại tài liệu, bảng đầu, Lịch sử, sửa thân, không xóa, ghi vào đâu, đặt tên, mã định danh, khuôn cứng / khuôn mở | mọi tài liệu |
| `11-reporting` | `RT` | Báo cáo cuối mỗi việc: làm gì, kiểm gì, kết quả; dòng **Server** (có cần thao tác server không) | — |

## 9. Agents

Ghi theo đúng ma trận chủ sở hữu (mục 7.10). Mọi vai trò khi gặp vấn đề ngoài quyền: ghi bằng chứng vào chỗ của mình rồi trả về `orchestrator`.

| Vai trò | Đọc | Ghi (làm chủ) | Không được |
|---|---|---|---|
| `orchestrator` | Mọi tài liệu, kết quả CI/CD | Mục *Vấn đề* (file mốc, `test.md`; cấp mã ISS); commit hộ `spec-writer` / `planner`; chạy `charter index` + `charter check`; mở PR ở mọi repo; báo cáo | Sửa code hay tài liệu của vai trò khác; quyết thay vai trò; bỏ qua cổng duyệt |
| `spec-writer` | REQ, specs, contracts, glossary, architecture | REQ, SPEC, prototype, glossary; chuyển SPEC `Hiện hành` / REQ `Hoàn thành` lúc tổng kết phase | Sửa code; tự chuyển spec sang `Đã duyệt` |
| `planner` | REQ, SPEC, backlog, decisions, file mốc, test.md, phase trước | phase.md, summary.md, backlog, release, ghi chú phát hành | Sửa code; đổi DoD đã duyệt khi chưa duyệt lại |
| `implementer` | SPEC, phase, checkpoint, contracts, repositories, architecture | Code (nhánh của mốc), unit test, checkpoint, contracts, tài liệu sống kỹ thuật, file mốc (phần của mình) | Push lên nhánh nền; merge; làm ngoài phạm vi mốc; tự sửa SPEC / phase khi vướng (ghi *Vướng mắc*) |
| `reviewer` | Diff, SPEC, mốc, checkpoint, rules, ma trận chủ sở hữu | *Kết quả review* trong file mốc; trả lại mọi diff chạm `.charter/` | Sửa code (trả `implementer` sửa) |
| `tester` | phase (DoD), SPEC, REQ, contracts, access | `test.md`, `tests/`, *Kiểm trên dev* trong file mốc | Sửa code nghiệp vụ; sửa dữ liệu ngoài luồng app trên môi trường dùng chung; tự ghi Backlog |

- File vai trò trong `agents/` gồm: mục tiêu, đầu vào, các bước, đầu ra, tiêu chí xong, giới hạn.
- Đầu mỗi file vai trò có phần khai báo trung lập (mô tả, nhóm công cụ cần dùng), kể cả `orchestrator` để 6 file cùng khuôn. Nhóm công cụ: `read`, `search`, `edit`, `shell`; adapter Claude ánh xạ: Read; Grep / Glob; Edit / Write; Bash. Adapter của mọi agent bỏ qua `orchestrator` khi sinh sub-agent, vì đó là agent chính. Adapter dịch phần khai báo sang định dạng của từng agent, ví dụ `.claude/agents/<tên>.md` có frontmatter `name`, `description`, `tools`. Thân file mỏng chỉ trỏ về `.charter/agents/<tên>.md` (mục 14).

## 10. Quyền và an toàn

- `access.md` (có commit) là **ma trận môi trường × hành động**, mỗi ô là *được làm* / *phải hỏi* / *cấm*. Nó cũng liệt kê host, tài khoản dùng cho việc gì, file secret ở đâu, nhưng không ghi giá trị.
- `access.local.md` (gitignore) chứa giá trị bí mật (mật khẩu, key, token, tài khoản test) và thông tin phụ thuộc máy (khối `env` của agent, mục 10.1).
- `charter check` kiểm tra `*.local.md` có trong `.gitignore` và quét secret trong file có commit.

```markdown
| Hành động | local | dev | prod |
|---|---|---|---|
| Đọc DB | Được | Được | Cấm |
| Ghi / xóa DB trực tiếp | Được | Cấm (qua app / API) | Cấm |
| SSH server | — | Được, chỉ đọc | Cấm |
| Dừng / khởi động container | Được | Phải hỏi | Cấm |
| Deploy | — | Qua CI/CD (merge PR) | Phải hỏi |
```

- GitHub: xem mục 10.1. Các nhánh chính bật **branch protection** theo chế độ tài khoản ở 10.1.
- Hành động không có trong ma trận thì mặc định *phải hỏi*.
- `.charter/` (và repo `charter-kit`) **cấm ghi** với mọi vai trò trong dự án. Được kiểm bằng `charter check` (`.charter/` phải sạch, khớp tag) và `reviewer`; về sau có thể thêm hook của agent để chặn ghi.

### 10.1. Tài khoản GitHub của agent

Có hai chế độ, khai báo trong `charter.toml`:

```toml
[agent]
mode   = "charter"          # "personal" | "charter"
remote = "charter-origin"   # remote agent dùng để push: "origin" (personal) | "charter-origin" (charter)
```

| | **personal**: dùng chung tài khoản cá nhân | **charter**: tài khoản riêng cho agent |
|---|---|---|
| Git | Remote `origin` (khóa SSH cá nhân) | Remote **`charter-origin`**, host alias SSH riêng (ví dụ `charter-github`) với khóa của tài khoản charter |
| `gh` | Thư mục cấu hình `gh` cá nhân (`GH_CONFIG_DIR`) | Thư mục cấu hình `gh` của tài khoản charter |
| PR đứng tên | Chủ dự án | Tài khoản charter |
| Bắt buộc approve | ❌ Không bật được: GitHub không cho tác giả tự approve PR của mình. Chủ dự án xem PR rồi tự merge | ✅ Bật đủ branch protection: bắt buộc PR + 1 approve |
| Quyền của agent | Toàn bộ quyền của chủ dự án | Chỉ quyền cấp cho tài khoản charter (*Write* trên repo dự án, không Admin) |
| Hợp với | Dự án cá nhân nhỏ, muốn thiết lập nhanh | Muốn kiểm soát thật, thu hồi quyền agent độc lập |

Ở cả hai chế độ, commit của agent đứng tên agent nhờ `GIT_AUTHOR_*` / `GIT_COMMITTER_*` (chế độ personal: có thể đặt tên dạng `<chủ dự án> (agent)` để phân biệt).

**Thiết lập chế độ charter** (chủ dự án làm, một lần mỗi máy; ví dụ tài khoản `<org>-charter`):

| # | Việc | Ví dụ |
|---|---|---|
| 1 | Tạo tài khoản GitHub cho agent, cấp *Write* vào các repo dự án; bật branch protection cho nhánh nền (bắt buộc PR + 1 approve, không cho vượt) | — |
| 2 | Tạo khóa SSH, thêm public key vào tài khoản charter | `ssh-keygen -t ed25519 -f ~/.ssh/charter_ed25519 -C "<org>-charter"` |
| 3 | Thêm host alias vào `~/.ssh/config` (khối của chủ dự án cũng nên có `IdentitiesOnly yes` để hai khóa không lẫn) | xem khối dưới |
| 4 | Thêm remote `charter-origin` vào mọi repo trong `src/`; `origin` của chủ dự án giữ nguyên | `git -C src/<repo> remote add charter-origin charter-github:<org>/<repo>.git` (hoặc `charter agent` tự thêm theo `charter.toml`) |
| 5 | Đăng nhập `gh` cho tài khoản charter vào thư mục riêng, **kèm `--insecure-storage`**, chọn giao thức SSH (không để `gh` thêm credential helper HTTPS vào `~/.gitconfig`); `chmod 700` thư mục | `GH_CONFIG_DIR=~/.config/charter-gh gh auth login --insecure-storage` |
| 6 | Ghi khối `env` vào `access.local.md`; chạy `charter agent <tên>` để ghi vào cấu hình local của agent (Claude: khóa `env` trong `.claude/settings.local.json`, gitignore) | xem khối dưới |
| 7 | Kiểm tra định danh | xem lệnh dưới |

```
Host charter-github
  HostName github.com
  User git
  IdentityFile ~/.ssh/charter_ed25519
  IdentitiesOnly yes
```

Khối `env` trong `access.local.md` (khuôn cứng):

```env
GH_CONFIG_DIR=/home/<user>/.config/charter-gh
GIT_AUTHOR_NAME=<org>-charter
GIT_AUTHOR_EMAIL=<email noreply của tài khoản charter>
GIT_COMMITTER_NAME=<org>-charter
GIT_COMMITTER_EMAIL=<email noreply của tài khoản charter>
```

Chế độ personal chỉ cần bước 5 – 7 với thư mục `gh` cá nhân và tên commit của agent; không có remote riêng.

**Vì sao phải `--insecure-storage`.** Mặc định `gh` lưu token vào keyring của hệ thống, và keyring dùng chung cho cả máy, không tách theo `GH_CONFIG_DIR`. Nhiều thư mục `gh` (cá nhân, agent, công ty…) sẽ đè token của nhau: `gh auth status` vẫn hiện tên tài khoản theo `hosts.yml` của thư mục, nhưng lệnh thật lại chạy bằng token của lần đăng nhập gần nhất. Với `--insecure-storage`, token nằm trong `hosts.yml` của từng thư mục (ngoài mọi repo, quyền `700`), nên các thư mục tách hẳn nhau. Phương án khác: cấp token qua biến `GH_TOKEN` đọc từ file local. Biến `GH_TOKEN` / `GITHUB_TOKEN` trong shell được ưu tiên hơn `GH_CONFIG_DIR`, nên không được đặt chung trong `~/.bashrc`.

**Khi làm việc**

| Việc | Chủ dự án | Agent (charter) |
|---|---|---|
| Lấy code | `git pull` (origin) | `git fetch` qua `origin` hoặc `charter-origin` |
| Push | `git push` (origin) | `git push charter-origin phase-<NN>/…` (luôn qua `agent.remote`) |
| PR / Actions | `gh` với thư mục cá nhân | `gh pr create -R <org>/<repo> --head phase-<NN>/…`, `gh run list -R <org>/<repo>` (luôn ghi `-R`, vì repo có hai remote trỏ cùng một repo GitHub) |

- Git qua SSH (clone / fetch / pull / push) và `gh` qua API (PR, Actions) là hai kênh xác thực riêng. Mỗi bên dùng đúng **một cặp** khóa SSH + token `gh` của cùng một tài khoản.
- Phương án thay khóa SSH bằng token: `charter-origin` dùng HTTPS, git lấy mật khẩu từ token `gh` của charter (credential helper `gh auth git-credential`). Gọn hơn một bước nhưng một token vừa push vừa mở PR được; kit mặc định dùng khóa SSH.
- Luật: agent chỉ push lên nhánh làm việc (`phase-<NN>/…`, `req-<NNNN>-<slug>`; mục 11) qua `agent.remote`, không push nhánh nền, không merge. `reviewer` và `charter check` kiểm.
- `access.md` (có commit) chỉ ghi chính sách: chế độ nào, quyền của tài khoản agent, không được merge. Đường dẫn và tên tài khoản phụ thuộc máy ở `access.local.md`; private key và token không nằm trong file nào của repo.

**Kiểm tra định danh** (`orchestrator` chạy đầu mỗi phiên, so với tên tài khoản khai báo; sai thì dừng và báo chủ dự án):

```bash
gh api user --jq .login   # phải đúng tên tài khoản khai báo trong access.local.md
                          # (không dựa vào gh auth status, cũng không dựa vào "lệnh chạy được")
ssh -T charter-github     # chế độ charter: "Hi <org>-charter!"
git var GIT_AUTHOR_IDENT  # tên / email commit của agent
```

## 11. Git và PR

- **Nhánh:** `phase-<NN>/m<k>-<slug>`, tạo từ nhánh nền của từng repo (khai báo trong `charter.toml`, ví dụ `develop` / `main`). Nhánh tự xóa sau khi merge (GitHub: *Automatically delete head branches*).
- **Mốc đụng nhiều repo:** mỗi repo một PR, cùng tên nhánh; các PR link chéo nhau; mô tả ghi thứ tự merge nếu có phụ thuộc (ví dụ thư viện chung trước, service sau, tài liệu cuối).
- **PR xếp chồng giữa các mốc** (khi chưa merge mốc trước mà mốc sau cần code của nó): nhánh mốc sau tạo từ nhánh mốc trước, mô tả PR ghi *"merge sau PR của M<k>"* (mục 6.8).
- **Repo tài liệu** cũng đi theo nhánh + PR như repo code:

  | Việc | Nhánh | Commit |
  |---|---|---|
  | Yêu cầu mới (REQ, SPEC) | `req-<NNNN>-<slug>` | `REQ-<NNNN> [spec-writer]: …` |
  | Kế hoạch phase | `phase-<NN>/plan` | `PH-<NN> [planner]: …` |
  | Mốc (file mốc, checkpoint, tài liệu kỹ thuật) | `phase-<NN>/m<k>-<slug>` | `PH-<NN>/M<k> [<vai-trò>]: …` |
  | ISS dẫn tới sửa REQ / SPEC / kế hoạch giữa phase | `phase-<NN>/iss-<k>` | `ISS-<NN>-<k> [<vai-trò>]: …` |
  | Ghi chép sau merge của cả phase: `Đã merge` (`implementer`), *Kiểm trên dev* + `Đã kiểm trên dev` (`tester`), dòng / trạng thái *Vấn đề* (`orchestrator`) | `phase-<NN>/dev` | `PH-<NN>/M<k> [<vai-trò>]: …` |
  | Đóng phase: `test.md` + `summary.md` + chuyển SPEC `Hiện hành` / REQ `Hoàn thành` | `phase-<NN>/close` | `PH-<NN> [<vai-trò>]: …` |

  Nguyên tắc: chỉ tách nhánh riêng khi nội dung cần chủ dự án duyệt hoặc phải merge cùng code; phần ghi chép thì gộp.
  - `phase-<NN>/dev`: các đợt kiểm cộng dồn vào một PR mở sẵn; chủ dự án merge lúc tiện. Merge rồi thì đợt sau tạo lại nhánh cùng tên.
  - `orchestrator` commit dòng *Vấn đề* trên cùng nhánh với bằng chứng (cùng file).
  - Giữa hai lần merge PR `dev`, nhánh nền có thể chưa có `Đã kiểm trên dev`; khi xét điều kiện sang bước 7, `orchestrator` đọc nhánh `phase-<NN>/dev`.
  - Bản sửa không nằm trên `dev`: sửa tài liệu cần duyệt đi `phase-<NN>/iss-<k>`, sửa code đi `phase-<NN>/m<k>-fix-<slug>`. Kết quả kiểm lại và trạng thái ISS ghi lại trên `dev`.
  - Trạng thái phase trong `phase.md` đổi trên nhánh của bước gây ra nó: `Đang làm` (phase được duyệt) trên `phase-<NN>/plan`, cùng lúc điền ô *Duyệt*; `Kiểm thử` (bắt đầu bước 7) và `Hoàn thành` (tổng kết được duyệt) trên `phase-<NN>/close`; về `Đang làm` vì thêm mốc mới sau tầng 3 trên `phase-<NN>/iss-<k>` của ISS dẫn tới mốc đó.
- **Commit:** có mã và vai trò (`PH-03/M2 [implementer]: …`, các dạng khác theo bảng trên); thông điệp theo ngôn ngữ dự án; trailer theo cấu hình agent. Vai trò trong commit giúp `charter check` đối chiếu file thay đổi với quyền của vai trò.
- **Ai commit, push:**
  - vai trò có `shell` tự commit phần của mình: `implementer` (repo code, và phần của mình trong repo tài liệu như file mốc, checkpoint, trên nhánh của mốc); `reviewer`, `tester` (phần của mình trong repo tài liệu);
  - `orchestrator` commit hộ `spec-writer` và `planner` (không có `shell`) ở repo tài liệu, mỗi commit ghi đúng tag vai trò; cộng phần của chính nó;
  - vai trò commit nhánh nào thì push nhánh đó.
- **Trước commit / PR ở repo tài liệu:** có tài liệu mới hoặc đổi trạng thái thì `orchestrator` chạy `charter index` rồi `charter check`.
- **PR:** mẫu gồm: Mốc · Làm gì · Đối chiếu DoD / SPEC · Kết quả review · Kiểm thử đã chạy (tầng 1) · Tài liệu đã cập nhật · Vấn đề ISS liên quan · **Ảnh hưởng server**. Chỉ `orchestrator` mở PR, ở mọi repo; chỉ chủ dự án approve và merge.
- **Luồng duyệt tài liệu:** chủ dự án duyệt nội dung trong chat → vai trò chủ điền ô *Duyệt* → `orchestrator` mở PR repo tài liệu → chủ dự án merge (thủ tục).
- **Sửa lỗi sau merge:** nhánh mới `phase-<NN>/m<k>-fix-<slug>` (hoặc mốc mới do `planner` thêm), ghi mã ISS trong PR.

## 12. CLI `charter`

Viết bằng bash + Python 3 thư viện chuẩn, không cần cài thêm. Chạy từ gốc repo tài liệu: `.charter/bin/charter <lệnh>`.

| Lệnh | Làm gì |
|---|---|
| `init` | Hỏi vài câu (tên dự án, ngôn ngữ, repo code, script trung tâm; môi trường nằm ở ma trận `access.md`, dự án tự sửa) → tạo `charter.toml` + **khung tài liệu bắt buộc còn thiếu** (tài liệu sống, `repositories/<repo>.md` cho từng repo khai báo, `backlog.md`, `decisions.md`, `access*.md`, thư mục `requirements/`, `specs/`, `contracts/`, thư mục còn rỗng có `.gitkeep`; `contracts/<service>.md`, `errors.md` do `implementer` tạo khi có contract / mã lỗi đầu tiên), thêm `src/` và `*.local.md` vào `.gitignore`; sinh `AGENTS.md`; cuối cùng chạy `index` để có mục lục. Không ghi đè tài liệu đã có; `AGENTS.md` là file sinh nên chạy lại `init` thì sinh lại. Tài liệu **theo việc** (REQ, SPEC, phase, file mốc, test, summary) và **tùy chọn** (prototype, checkpoint, `releases/`, `tests/`) do vai trò chủ tạo từ mẫu khi bước đó xảy ra |
| `agent <claude\|gemini>` | Bật một agent: sinh file mỏng theo adapter (file điểm vào nạp `AGENTS.md`, khai báo sub-agent, settings); thêm file local của adapter vào `.gitignore` (Claude: `.claude/settings.local.json`); ghi `charter.lock`. Chạy cho nhiều agent trong cùng dự án được. Agent đọc thẳng `AGENTS.md` (Codex…) không cần lệnh này |
| `sync` | Dùng sau khi nâng version kit (mục 13.1) |
| `check` | Kiểm tra: `.charter/` sạch và khớp tag; đủ tài liệu bắt buộc; tài liệu khuôn cứng đúng cấu trúc (bảng đầu, các mục bắt buộc); tài liệu khuôn mở chỉ kiểm có mặt; Cập nhật khớp dòng cuối Lịch sử; link không hỏng; mã cũ còn sót; secret; gitignore; mục lục đã cập nhật; commit có vai trò và chỉ đổi file thuộc quyền vai trò đó (bảng `[owners]` trong manifest, cộng `[owners]` trong `charter.toml`). Commit không có vai trò chỉ cảnh báo (chế độ personal không phân biệt được commit của agent và chủ dự án); commit có vai trò mà đổi file ngoài quyền là lỗi. Ngoại lệ quyền: mục lục do `index` sinh thì vai trò nào commit cũng được; `decisions.md` mọi vai trò ghi thêm; file mốc nhiều vai trò cùng ghi, phần chia theo mục do `reviewer` kiểm. Phạm vi mặc định: commit chưa push, hoặc `--since <ref>`. Link mã hóa URL (`%20`…) được giải mã trước khi kiểm |
| `index` | Đọc bảng đầu tài liệu duyệt → sinh mục lục `docs/requirements/README.md` (kèm phase suy ra từ REQ → SPEC → phase), `docs/specs/README.md`, `task-phases/README.md` (phase, trạng thái từng mốc từ file mốc, vấn đề ISS chưa đóng, ràng buộc *Hiệu lực* trong decisions; **góp ý cho quy trình** gom từ mọi `summary.md` + ISS nhãn *Quy trình* chưa tổng hợp). `README.md` có sẵn ở chỗ mục lục mà không phải file kit sinh thì `index` / `init` không ghi đè: dừng và báo chủ dự án chuyển nội dung đi; `check` báo lỗi |

**`charter.toml`** (ví dụ):

```toml
project = "<tên dự án>"
kit_version = "1.0.0"
language = "vi"
central_script = "scripts/<setup-script>.sh"

[agent]
mode   = "personal"         # init ghi mặc định; đổi chế độ thì sửa tay (mục 10.1)
remote = "origin"

[docs]
requirements = "docs/requirements/"
specs        = "docs/specs/"
prototypes   = "docs/prototypes/"
contracts    = "docs/contracts/"
architecture = "docs/architecture.md"
repositories = "docs/repositories/"
development  = "docs/development.md"
deployment   = "docs/deployment.md"
release      = "docs/release.md"
releases     = "docs/releases/"
operations   = "docs/operations.md"
glossary     = "docs/glossary.md"
phases       = "task-phases/"
backlog      = "task-phases/backlog.md"
decisions    = "task-phases/decisions.md"
tests        = "tests/"
access       = "access.md"

[owners]                    # tùy chọn: đường dẫn ngoài tài liệu, cộng thêm vào [owners] của manifest (mục 7.10)
implementer = ["infrastructure/", "scripts/"]

[[repos]]
name = "caro-game-service"
path = "src/caro-game-service"
base_branch = "develop"
```

**`charter.lock`** liệt kê các agent đã bật và mọi file do kit sinh (`AGENTS.md`, file mỏng của từng agent) kèm hash và version kit đã sinh.

## 13. Nâng version và tinh chỉnh kit

### 13.1. Nâng version kit trong dự án

```
git -C .charter checkout v1.3.0
.charter/bin/charter sync
  ├─ đối chiếu manifest mới với charter.toml
  │    ├─ bí danh mã cũ → tự đổi khóa trong charter.toml
  │    ├─ thiếu tài liệu bắt buộc mới → báo; chạy `charter init` để tạo đúng file thiếu
  │    └─ deprecated → in hướng dẫn migration; dừng nếu là major
  ├─ rules / vai trò mới có hiệu lực ngay từ lúc checkout (agent đọc thẳng .charter/)
  ├─ sinh lại AGENTS.md (bảng mã tài liệu) và file mỏng của mọi agent đã bật
  │    ├─ xóa file có trong charter.lock cũ mà version mới không còn
  │    └─ file bị sửa tay (hash lệch) → báo + lưu .bak, rồi mới ghi
  ├─ in tóm tắt rules thay đổi giữa hai version
  └─ chạy check
```

Kết quả gom vào một PR "nâng charter-kit v1.3.0" (submodule, `charter.toml`, `charter.lock`, `AGENTS.md`, file mỏng của các agent).

| Kit thay đổi | Xử lý | Tài liệu dự án |
|---|---|---|
| Thêm tài liệu bắt buộc mới | `sync` báo, `init` tạo file thiếu, thêm dòng vào `charter.toml` | Chỉ thêm file |
| Đổi đường dẫn mặc định | Không ảnh hưởng; dự án giữ đường dẫn trong `charter.toml` | Không đụng |
| Đổi tên mã tài liệu | Manifest có bí danh `cũ → mới`; `sync` đổi khóa trong `charter.toml` | Không đụng |
| Tách / gộp / bỏ tài liệu | Manifest đánh dấu *deprecated* + hướng dẫn migration; bí danh còn tới major kế tiếp; `sync` không tự chuyển nội dung | Dự án tự chuyển (agent làm, chủ dự án duyệt qua PR) |
| Đổi / tách / bỏ file rule hoặc vai trò | Rules đọc thẳng từ `.charter/` nên tự có hiệu lực; file mỏng của vai trò bị bỏ được xóa theo `charter.lock` | Không đụng |
| Đổi mã mục rule (`[WF-3c]`) | Manifest có bí danh; `check` báo mã cũ còn sót trong tài liệu | Sửa link theo báo cáo |

**Version:**
- patch: sửa câu chữ;
- minor: thêm rule hoặc tài liệu, có bí danh, tương thích ngược;
- major: bỏ bí danh hoặc đổi cấu trúc; `sync` dừng, phải migration trước.

### 13.2. Vòng góp ý và tinh chỉnh kit

**Loại góp ý**

| Loại | Dấu hiệu | Hướng sửa kit |
|---|---|---|
| Thiếu luật | Phải làm lại, hỏi lại cùng một chuyện, tình huống không có đường xử lý | Thêm luật / mẫu |
| Không hợp lý | Theo đúng luật mà kết quả tệ hơn, hoặc phải phá luật mới làm được | Sửa luật |
| Mơ hồ | Agent hiểu khác ý chủ dự án; hai vai trò hiểu hai cách | Viết lại cho rõ, thêm ví dụ |
| Mâu thuẫn | Hai luật chỉ hai hướng ngược nhau | Chọn một, sửa / bỏ cái còn lại |
| Thừa / nhiễu | Tài liệu / mục không ai đọc, luật chưa từng áp dụng, agent bị phân tâm | Bỏ hoặc gộp |

Không phải góp ý cho kit: thiếu **thông tin dự án** (ví dụ `deployment.md` thiếu bước, `access.md` thiếu host). Sửa ngay trong tài liệu dự án.

**Luồng**

```
Phiên dự án                                   Phiên kit (repo charter-kit, phiên riêng)
───────────                                   ─────────────────────────────────────────
gặp vấn đề do luật → ISS nhãn Quy trình
cuối phase: planner gom → summary.md
  "Góp ý cho quy trình" ⛔ (duyệt cùng tổng kết)
charter index gom mọi góp ý của dự án ──────► chủ dự án chọn góp ý đáng xử lý → backlog.md của kit (kèm nguồn)
                                              agent của phiên kit soạn thay đổi, cân nhắc tác động lên mọi dự án
                                              PR vào charter-kit ⛔ → tag version mới + CHANGELOG (ghi góp ý nguồn)
checkout tag mới + charter sync ◄────────────
  (PR của dự án ⛔)
```

- Mỗi góp ý trong `summary.md` ghi: loại, luật / mẫu liên quan (mã mục `[XX-nx]`), bằng chứng (ISS, mốc), đề xuất sửa.
- Chủ dự án là người quyết định góp ý nào được xử lý. Agent của phiên kit chỉ soạn thay đổi, không tự phát hành.
- Phiên kit **không** mở từ phiên dự án và không sửa tài liệu của dự án nào; phiên dự án **không** sửa kit. Hai bên chỉ trao đổi qua góp ý (chiều đi) và tag version (chiều về).

## 14. Điểm vào agent và adapter

### 14.1. Phân vai các file

| File | Sinh bởi | Vai trò |
|---|---|---|
| `AGENTS.md` | `charter init` (cập nhật bởi `sync`) | **Điểm vào chung mọi agent:** thứ tự đọc ở đầu phiên, bảng *Mã tài liệu* → đường dẫn (từ `charter.toml`), trỏ tới `.charter/rules/00-index.md`, danh sách vai trò (`.charter/agents/`), nơi xem ràng buộc đang hiệu lực. Codex và các công cụ đọc `AGENTS.md` dùng được ngay |
| `CLAUDE.md` | `charter agent claude` | Rất ngắn: nạp `AGENTS.md` (`@AGENTS.md`) + ghi chú riêng cho Claude. Claude Code đọc `CLAUDE.md`, không tự đọc `AGENTS.md` |
| `.claude/agents/<vai-trò>.md` | `charter agent claude` | Khai báo sub-agent theo định dạng Claude (frontmatter); thân trỏ về `.charter/agents/<vai-trò>.md`. Chỉ sinh cho 5 sub-agent; `orchestrator` là agent chính nên không sinh file này, `AGENTS.md` yêu cầu agent chính làm theo `.charter/agents/orchestrator.md` |
| `.claude/settings.json` | `charter agent claude` | Quyền mặc định của Claude: `permissions.deny` chặn ghi `.charter/` (`Edit(/.charter/**)`; luật `Edit` của Claude phủ mọi công cụ ghi file, gồm `Write`); `allow` để rỗng |
| `.claude/settings.local.json` | `charter agent claude` | Biến môi trường của agent (khóa `env`: `GH_CONFIG_DIR`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`), lấy từ khối `env` trong `access.local.md` (mục 10.1). Gitignore, phụ thuộc máy: `charter agent` chỉ cập nhật khóa `env`, giữ các khóa khác (ví dụ quyền riêng theo máy), không ghi vào `charter.lock` |
| `GEMINI.md` + `.gemini/` | `charter agent gemini` | Tương tự Claude: nạp `AGENTS.md` + phần riêng Gemini; vai trò thành chế độ làm việc nếu không hỗ trợ sub-agent |

**Chặn ghi `.charter/`:** adapter chặn ghi `.charter/` nếu agent có cơ chế quyền. Agent không có adapter (đọc thẳng `AGENTS.md`) thì không chặn cứng. Luật cấm ghi vẫn áp cho mọi agent qua rules, `charter check` và `reviewer`.

Mọi file sinh ra có dòng đầu: *Sinh bởi charter-kit vX.Y.Z — không sửa tay, chạy `charter sync`*. Khi chưa có `sync` (v0.x), dòng này ghi lệnh thật sự sinh lại file: `AGENTS.md` → `charter init`, file của adapter → `charter agent <tên>`. File JSON không có chú thích nên không có dòng này; `charter.lock` ghi kèm hash.

### 14.2. File mỏng, không symlink

Ví dụ `.claude/agents/implementer.md`:

```markdown
---
name: implementer
description: Triển khai một mốc trong phase theo spec và kế hoạch đã duyệt
tools: Read, Grep, Glob, Edit, Write, Bash
---
<!-- Sinh bởi charter-kit v1.0.0 — không sửa tay, chạy `charter sync` -->
Đọc và làm đúng theo `.charter/agents/implementer.md`.
```

- Nội dung vai trò chỉ ở `.charter/agents/`. Nâng kit thì nội dung mới có hiệu lực ngay; file mỏng chỉ phải sinh lại khi phần khai báo (mô tả, công cụ) đổi.
- **Không dùng symlink**, vì:
  - mỗi agent đòi định dạng riêng, ví dụ Claude cần frontmatter mà file trung lập trong kit không có;
  - symlink dễ hỏng trên Windows, với một số cấu hình git, hoặc với công cụ không theo symlink ra ngoài thư mục.
- Bật nhiều agent không nhân đôi rules; mỗi agent chỉ thêm một lớp file mỏng.

## 15. README của repo kit

1. **charter-kit là gì:** bộ luật + khung tài liệu cho agent AI phát triển mọi loại ứng dụng theo quy trình có duyệt.
2. **Mô hình quản lý tập trung:** gắn vào repo tài liệu gốc (submodule `.charter/`, ghim tag), không gắn vào repo code; **mọi repo code clone vào `src/`** (gitignore), mỗi repo giữ git / remote riêng; agent làm việc từ gốc repo tài liệu; sơ đồ thư mục.
3. **Cài đặt và các lệnh:** `submodule add` → `init` → `agent` (bật được nhiều agent: Claude, Gemini…); `sync`, `check`, `index`; clone dự án có submodule.
4. **Agent làm việc thế nào:** luồng REQ → SPEC → PHASE → mốc → review → PR → kiểm trên dev → test → tổng kết; ba tầng kiểm thử; vai trò điều phối và cách định tuyến vấn đề; vai trò từng sub-agent và tài liệu nó làm chủ; các cổng duyệt; không tự merge.
5. **Các tài liệu trong cấu trúc:** bảng giải thích **mọi** file / thư mục (loại, dùng để làm gì, ai viết, khi nào cập nhật), kèm link tới mẫu trong `templates/` và rule tương ứng.
6. **Cấu trúc tài liệu:** tài liệu duyệt / sống, mã định danh, bảng đầu, Lịch sử, ghi vào đâu.
7. **Quyền và an toàn:** `access.md` / `access.local.md`, token tối thiểu quyền, branch protection.
8. **Nâng version và góp ý:** checkout tag → `sync`; quy ước version; bí danh và migration; dự án không sửa kit mà ghi *Góp ý cho quy trình*; tinh chỉnh kit ở phiên riêng tại repo `charter-kit`.
9. **Luật không đổi:** không sửa `.charter/`; không sửa tay thư mục agent; `init` không ghi đè tài liệu đã có.

## 16. Lộ trình

| Bước | Nội dung | Xong khi |
|---|---|---|
| 1. MVP (tối thiểu, theo N8) | `rules/` 00–11, 6 vai trò (`orchestrator` + 5 sub-agent), `templates/` đầy đủ, `AGENTS.md` + adapter `claude`, lệnh `init` / `agent` / `check` / `index`, README, `manifest.toml`, tag `v0.1.0` | `init` + `agent claude` trên một thư mục trống ra đúng cấu trúc mục 5; `check` sạch |
| 2. Áp vào Plexo | Chuyển tài liệu Plexo sang cấu trúc mới (đổi tên file, bảng đầu, REQ, contracts tách khỏi spec, `access.md`); chạy thử một phase nhỏ theo luồng PR | Phase thử hoàn thành theo đúng quy trình. Đánh giá: tài liệu / mục nào không ai đọc thì bỏ, luật nào agent hay làm sai thì rút gọn, chỗ thiếu gây lỗi thật thì thêm → `v0.2.0` |
| 3. Hoàn thiện | Lệnh `sync` (bí danh, migration, `charter.lock`); adapter `gemini`; `v1.0.0` | Nâng từ `v0.x` lên `v1.0.0` trên Plexo bằng `sync` không mất tài liệu |

## 17. Quyết định đã chốt (trước là câu hỏi mở)

| # | Câu hỏi | Chốt |
|---|---|---|
| Q1 | Repo `charter-kit` public hay private? | (2026-12-25) **Public.** Dự án dùng kit có thể là repo public (như Plexo), người clone phải tải được submodule; kit không chứa gì bí mật |
| Q2 | Ma trận quyền mặc định trong mẫu `access.md` | (2026-12-25) Bảng ví dụ ở mục 10 làm mặc định; hành động không có trong ma trận thì *phải hỏi*; mỗi dự án tự chỉnh `access.md` |
| Q3 | Định dạng file cấu hình / manifest | (2026-12-25) **TOML**: file cấu hình dự án đặt tên **`charter.toml`** (thay cho `charter.config`), manifest của kit là `manifest.toml`; CLI đọc bằng `tomllib` (Python ≥ 3.11) |
| Q4 | Bộ hồi quy đặt ở đâu? | (2026-12-25) Mặc định `tests/` ở repo tài liệu (kiểm thử xuyên service); dự án đổi được trong `charter.toml` |
| Q5 | Nội dung chi tiết từng rule / agent | (2026-12-25) Viết trong bước MVP; chủ dự án duyệt theo nhóm: rules → agents → mẫu tài liệu |
| Q6 | Định dạng mã mục luật | (2026-12-26) `[XX-nx]`: tiền tố của file, số mục, chữ cái của ý. Tiền tố: `IX AR RP RS EN RL OP WF AS GP DC RT` (mục 8) |
| Q7 | Danh sách mã `doc:` | (2026-12-26) 17 mã ở `00-index` là danh sách chuẩn; ví dụ `charter.toml` mục 12 ghi đủ |
| Q8 | "Chạm prod" phải dừng khi nào? | (2026-12-26) Khi thao tác trên prod ở ô *Cấm*, ở ô *Phải hỏi* mà chủ dự án chưa đồng ý, hoặc phát hiện đang chạm nhầm prod (mục 6.7) |
| Q9 | Ngôn ngữ của luật | (2026-12-26) Luật viết tiếng Việt; `language` chỉ áp cho tài liệu dự án và commit |
| Q10 | Chi tiết vai trò agents | (2026-12-27) Công cụ 4 nhóm `read` / `search` / `edit` / `shell`; giữ khai báo ở `orchestrator`, adapter bỏ qua khi sinh sub-agent; chỉ `orchestrator` cấp mã ISS, bằng chứng không ghi mã, cột Nguồn trỏ về bằng chứng; SPEC `Hiện hành` / REQ `Hoàn thành` chuyển lúc tổng kết phase; `implementer` đặt `Chờ PR` / `Đã merge`; `orchestrator` chạy `charter index` + `charter check` trước commit / PR repo tài liệu; vai trò có `shell` tự commit, `orchestrator` commit hộ `spec-writer` / `planner` và mở PR; nhánh repo tài liệu; luồng duyệt (mục 6.4, 7.3, 9, 11) |
| Q11 | Nhánh repo tài liệu cho ghi chép sau merge | (2026-12-27) Bản gộp: chỉ tách nhánh khi nội dung cần duyệt hoặc phải merge cùng code. `Đã merge`, *Kiểm trên dev* / `Đã kiểm trên dev`, dòng *Vấn đề* sau merge đi `phase-<NN>/dev` (một PR mở sẵn, cộng dồn); `test.md` + `summary.md` + chuyển trạng thái SPEC / REQ đi `phase-<NN>/close`; ISS sửa tài liệu đi `phase-<NN>/iss-<k>`, commit `ISS-<NN>-<k> [<vai-trò>]: …` (mục 11) |
| Q12 | Chi tiết mẫu tài liệu | (2026-12-27) Chủ dự án duyệt: tên mục và bảng đầu của mẫu cố định tiếng Việt, nội dung theo `language`, `charter check` kiểm theo tên tiếng Việt, bộ mẫu `en` ghi vào backlog kit (mục 7.11); ghi chú phát hành gồm Bộ phiên bản → Nội dung → Thứ tự deploy và migration → Rollback (mục 7.3). Phiên thiết kế trả lời, chủ dự án duyệt lúc commit: giữ tên file mẫu và tiêu đề `test.md` / `summary.md`; `summary.md` bỏ dòng Ngày, có Tạo / Cập nhật / Lịch sử, trạng thái `Nháp` → `Chờ duyệt` → `Đã duyệt`; bảng "Tài liệu \| Chuyển sang"; Lịch sử file mốc không có cột Duyệt; REQ có dòng Liên quan, mục Bổ sung ngay sau Nguyên văn; cột `errors.md` Mã \| HTTP \| Mô tả, glossary Tiếng Việt \| English \| Mã, backlog xóa dòng khi phase nhận việc, tên mục `access.md`; event cùng dạng bảng endpoint (mục 7.7); không thêm mẫu PR |
| Q13 | Chi tiết `AGENTS.md`, adapter `claude`, `manifest.toml` | (2026-12-27) Chủ dự án duyệt: adapter chặn ghi `.charter/` nếu agent có cơ chế quyền; adapter `claude` sinh `.claude/settings.json` với `permissions.deny` = `Edit(/.charter/**)`, `allow` rỗng; hook pre-commit để backlog kit (mục 14.1). Phiên thiết kế trả lời, chủ dự án duyệt lúc commit: dòng "Sinh bởi…" ở v0.x ghi lệnh sinh lại thật (`charter init` / `charter agent <tên>`), `init` chạy lại sinh lại `AGENTS.md` (mục 12, 14.1); file JSON không có dòng này, `charter.lock` ghi hash; `CLAUDE.md` có một câu ghi chú riêng; manifest giữ đường dẫn mặc định, bắt buộc, khuôn, mẫu và mẫu theo việc (mục 4); `init` tạo `repositories/<repo>.md` từng repo, không tạo file contract, thêm `src/`, `*.local.md` vào `.gitignore`, chạy `index` ở cuối; `agent claude` thêm `.claude/settings.local.json` vào `.gitignore`; thứ tự `tools` theo nhóm (mục 14.2) |
| Q14 | Chi tiết `charter init` / `charter agent` | (2026-12-27) Phiên thiết kế trả lời, chủ dự án duyệt lúc commit: thêm khóa `project` và khối `[agent]` mặc định `personal` / `origin` vào `charter.toml` (init không hỏi chế độ); init bỏ câu hỏi môi trường (ở ma trận `access.md`); thư mục bắt buộc còn rỗng có `.gitkeep`; `bin/charter.py` cạnh `bin/charter` (mục 4); file local của adapter (`gitignore = true`, ví dụ `.claude/settings.local.json`) chỉ cập nhật khóa `env`, giữ khóa khác, không ghi vào `charter.lock` (mục 14.1); quyền chung cho cả dự án ngoài phần kit sinh để backlog kit |
| Q15 | Chi tiết `charter check` / `charter index` | (2026-12-27) Phiên thiết kế trả lời, chủ dự án duyệt lúc commit: commit không có `[<vai-trò>]:` chỉ cảnh báo, commit có vai trò thì kiểm quyền đầy đủ; phạm vi mặc định là commit chưa push hoặc `--since <ref>`; bảng `[owners]` trong manifest với 3 ngoại lệ (mục lục, `decisions.md`, file mốc) (mục 12); 6 mẫu secret, không đoán theo từ khóa; ISS *Quy trình* chưa tổng hợp = cột Phân loại có "Quy trình" và phase chưa có `summary.md`; mã `[XX-nx]` không có trong manifest là lỗi, có bí danh thì gợi ý mã mới; cột các bảng mục lục do CLI đặt; `.gitignore` của kit (mục 4) |
| Q16 | Vị trí file trong `templates/` | (2026-12-27) Chủ dự án duyệt: cây `templates/` phản chiếu đúng cây repo tài liệu của dự án (mục 5): tài liệu đứng một mình ở thư mục cha, loại có nhiều file trong một thư mục thì mẫu nằm trong thư mục tương ứng. Chuyển `docs/requirement.md` → `docs/requirements/`, `docs/spec.md` → `docs/specs/`, `access/access*.md` → gốc `templates/`, mẫu phase / file mốc / checkpoint / test / summary → `task-phases/phase/`; giữ tên thư mục `releases/` (khớp `doc:releases`, không trùng `release.md`). Phát hành v0.1.1 (mục 4) |
| Q17 | Đường dẫn ngoài tài liệu cho vai trò | (2026-12-28) Chủ dự án chốt: kit không đưa `infrastructure/`, `scripts/`, `service/`, `ui/`… vào khuôn. Dự án tự khai báo trong `[owners]` của `charter.toml` (vai trò → danh sách đường dẫn), cộng thêm vào `[owners]` của manifest, không thay thế; `charter check` dùng phần gộp khi đối chiếu commit [GP-4b]. Không được khai báo `.charter/`, `charter.toml`, `doc:access`, đường dẫn tuyệt đối hay có `..` (mục 7.10). Phiên thiết kế trả lời, chủ dự án duyệt lúc commit: cũng không được chồng lên bất kỳ `doc:` nào theo cả hai chiều (nằm trong một doc như `docs/specs/`, hoặc chứa một doc như `docs/`, `task-phases/`) |
| Q18 | Cột và mục của `glossary.md` | (2026-12-28) Chủ dự án chốt: ba cột đầu bắt buộc, đúng thứ tự `Tiếng Việt \| English \| Mã`; sau đó dự án được thêm cột (ví dụ Ghi chú, Spec). Được chia mục `##` theo nhóm thuật ngữ; mỗi bảng trong mục theo cùng luật cột (mục 7.11) |

## Lịch sử

| Ngày | Nguồn | Thay đổi | Duyệt |
|---|---|---|---|
| 2026-12-25 | trao đổi thiết kế | Bản đầu — tổng hợp các điểm đã chốt | |
| 2026-12-25 | trao đổi thiết kế | AGENTS.md sinh lúc init; rules / vai trò đọc thẳng từ `.charter/` (mã `doc:<mã>` tra trong AGENTS.md); thư mục agent là file mỏng, không symlink; bật nhiều agent cùng dự án | |
| 2026-12-25 | trao đổi thiết kế | Ba tầng kiểm thử; vai trò `orchestrator` (Sổ điều phối, nguyên tắc định tuyến, cây phân loại, danh mục tình huống); file mốc riêng chia mục theo vai trò; checkpoint chỉ cho thiết kế kỹ thuật; ma trận chủ sở hữu tài liệu | |
| 2026-12-25 | trao đổi thiết kế | Gọn lại: bỏ Sổ điều phối riêng (thay bằng mục *Vấn đề* trong file mốc / `test.md` do `orchestrator` làm chủ); file mốc tạo khi mốc bắt đầu, chỉ ghi mục phát sinh; tài liệu tùy chọn chỉ tạo khi cần; REQ ngắn cho yêu cầu nhỏ; nguyên tắc N8 "chỉ thêm khi đau" | |
| 2026-12-25 | trao đổi thiết kế | REQ: vòng trạng thái thêm `Hoàn thành` / `Hủy` / `Trùng`, phase suy ra qua `charter index`, tiêu chí REQ mới hay Bổ sung, xử lý hủy yêu cầu; luật không xóa tài liệu duyệt, không dùng lại mã; mục 7.11 khuôn cứng / khuôn mở (tài liệu sống về hạ tầng tùy dự án, chỉ bắt buộc nội dung tối thiểu) | |
| 2026-12-25 | trao đổi thiết kế | Tách phiên: agent của dự án chỉ đọc `.charter/`, cập nhật kit ở phiên riêng tại repo `charter-kit` (N1, quyền, reviewer); câu phân loại 9 + nhãn *Quy trình*; mục *Góp ý cho quy trình* trong `summary.md`; `charter index` gom góp ý; mục 13.2 vòng góp ý và tinh chỉnh kit (`backlog.md`, `CHANGELOG.md` của kit) | |
| 2026-12-25 | trao đổi thiết kế | Tiêu chí gắn nhãn *Quy trình* (kit thiếu luật / có luật mà làm sót / có luật vẫn sót / sót lặp lại); mục 6.8: mốc đã đóng thì tạo mốc mới, chưa đóng thì mở rộng, lỗi ở tầng 3 đưa phase về *Đang làm*; làm song song giữa các mốc khi PR chưa merge (nhánh từ nền hoặc PR xếp chồng) | |
| 2026-12-25 | trao đổi thiết kế | Điều kiện bắt đầu tầng 2 (đã merge, CI/CD thành công, dev chạy đúng commit); `orchestrator` tự kiểm PR / CI/CD ở các thời điểm cố định, không phụ thuộc việc được báo; `deployment.md` thêm nội dung tối thiểu "cách xác nhận phiên bản đang chạy"; token đọc `gh` riêng | |
| 2026-12-25 | trao đổi thiết kế | Mục 10.1 tài khoản GitHub riêng cho agent: lý do, các bước thiết lập, khối `env` trong `access.local.md` (`GH_CONFIG_DIR`, `GIT_SSH_COMMAND` bỏ qua `~/.ssh/config`, `GIT_AUTHOR_*` / `GIT_COMMITTER_*`), `charter agent` ghi vào `.claude/settings.local.json`, kiểm tra định danh đầu phiên; một token `gh` cho cả mở PR và xem trạng thái | |
| 2026-12-25 | trao đổi thiết kế | Viết lại mục 10.1: hai chế độ `personal` / `charter` khai báo trong `charter.toml`; chế độ charter dùng remote riêng `charter-origin` + host alias SSH thay cho `GIT_SSH_COMMAND`; bảng thiết lập, cách làm việc của chủ dự án và agent, kiểm tra định danh | |
| 2026-12-25 | trao đổi thiết kế | Sửa mục 10.1 sau khi thử thực tế: đăng nhập `gh` kèm `--insecure-storage` vì keyring dùng chung làm các `GH_CONFIG_DIR` đè token nhau; không đặt `GH_TOKEN` chung trong shell; kiểm tra định danh bằng `gh api user --jq .login` so với tên khai báo | |
| 2026-12-25 | trao đổi thiết kế | Chốt Q1–Q5 (kit public; ma trận quyền mặc định; TOML, đổi tên `charter.config` → `charter.toml`; bộ hồi quy ở `tests/`; rules / agents viết và duyệt theo nhóm ở MVP); thêm `README.md` | 2026-12-25 |
| 2026-12-25 | trao đổi thiết kế | Sửa câu chữ: mục 17 Q3 ghi đúng tên cũ `charter.config`; ví dụ `charter.toml` ở mục 12 dùng placeholder trung lập cho `central_script` | 2026-12-25 |
| 2026-12-26 | trao đổi thiết kế | Chốt mã luật và mã tài liệu (Q6–Q9): mã mục `[XX-nx]` + bảng tiền tố (mục 8); 17 mã `doc:` chuẩn (ví dụ `charter.toml` mục 12); cách hiểu "chạm prod" (mục 6.7); luật viết tiếng Việt, `language` chỉ áp cho tài liệu dự án và commit; branch protection theo chế độ tài khoản (mục 10) | 2026-12-26 |
| 2026-12-27 | trao đổi thiết kế | Chốt vai trò agents (Q10): 4 nhóm công cụ trung lập, adapter bỏ qua `orchestrator`; chỉ `orchestrator` cấp mã ISS, cột Nguồn trỏ về bằng chứng; SPEC `Hiện hành` / REQ `Hoàn thành` chuyển lúc tổng kết phase; `orchestrator` chạy `charter index` + `charter check` trước commit / PR repo tài liệu; ai commit, push, mở PR; nhánh repo tài liệu; luồng duyệt (mục 6.1, 6.4, 7.3, 9, 10.1, 11) | 2026-12-27 |
| 2026-12-27 | trao đổi thiết kế | Chốt nhánh repo tài liệu bản gộp (Q11): chỉ tách nhánh khi cần duyệt hoặc phải merge cùng code; ghi chép sau merge gộp vào `phase-<NN>/dev` (một PR mở sẵn, cộng dồn); đóng phase trên `phase-<NN>/close` (thay `phase-<NN>/summary`); commit ISS dạng `ISS-<NN>-<k> [<vai-trò>]: …`; `orchestrator` xét điều kiện sang bước 7 trên nhánh `dev`; SPEC `Hiện hành` ghi rõ "đã lên dev"; làm rõ theo nguyên tắc trên: trạng thái phase đổi trên nhánh của bước gây ra nó (mục 6.1, 7.3, 11) | 2026-12-27 |
| 2026-12-27 | trao đổi thiết kế | Chốt mẫu tài liệu (Q12): tên mục mẫu cố định tiếng Việt, nội dung theo `language`, bộ mẫu `en` để backlog kit; thân ghi chú phát hành 4 mục; REQ có dòng Liên quan, mục Bổ sung sau Nguyên văn; bảng đầu và trạng thái `summary.md`; event cùng dạng bảng với endpoint (mục 7.3, 7.7, 7.11) | 2026-12-27 |
| 2026-12-27 | trao đổi thiết kế | Chốt `AGENTS.md`, adapter `claude`, `manifest.toml` (Q13): dòng "Sinh bởi…" ở v0.x ghi lệnh sinh lại thật; `init` tạo `repositories/<repo>.md`, thêm `.gitignore`, chạy `index`; manifest giữ dữ liệu cho CLI; adapter chặn ghi `.charter/` (Claude: `Edit(/.charter/**)`); thứ tự `tools` theo nhóm (mục 4, 12, 14) | 2026-12-27 |
| 2026-12-27 | trao đổi thiết kế | Chốt chi tiết `init` / `agent` (Q14): `project` và `[agent]` mặc định trong `charter.toml`; `init` không hỏi môi trường, tạo `.gitkeep` cho thư mục rỗng; file local của adapter chỉ cập nhật khóa kit quản, không vào `charter.lock`; `bin/charter.py` (mục 4, 12, 14.1) | 2026-12-27 |
| 2026-12-27 | trao đổi thiết kế | Chốt chi tiết `charter check` / `charter index` (Q15): commit không vai trò chỉ cảnh báo; `[owners]` trong manifest và 3 ngoại lệ quyền; mã luật không có trong manifest là lỗi; nhận diện ISS *Quy trình* chưa tổng hợp; cột mục lục; `.gitignore` của kit (mục 4, 12) | 2026-12-27 |
| 2026-12-27 | trao đổi thiết kế | Chốt vị trí mẫu (Q16): cây `templates/` phản chiếu cây repo tài liệu của dự án; chuyển mẫu REQ, SPEC, `access*.md`, mẫu theo phase; v0.1.1 (mục 4) | 2026-12-27 |
| 2026-12-28 | trao đổi thiết kế | Chốt `[owners]` của dự án trong `charter.toml` (Q17) và cột / mục của `glossary.md` (Q18); sửa lỗi link mã hóa URL, ghi đè README viết tay, `check` dừng khi file đã track bị xóa; `[owners]` không chồng lên `doc:`; v0.1.2 (mục 7.10, 7.11, 12) | 2026-12-28 |
