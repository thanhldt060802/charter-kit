# charter-kit

Bộ luật và khung tài liệu chung để **agent AI phát triển phần mềm theo một quy trình có duyệt**, dùng được cho mọi loại ứng dụng: web, app, game, dịch vụ.

Cắm kit vào repo tài liệu của dự án là có ngay:
- luật làm việc cho agent;
- các vai trò sub-agent: điều phối, viết spec, lập kế hoạch, triển khai, review, kiểm thử;
- khung tài liệu đầy đủ kèm mẫu.

Agent tự làm từ lúc nhận yêu cầu tới lúc mở PR. Chủ dự án chỉ duyệt ở các cổng: spec, kế hoạch, checkpoint, PR, tổng kết.

> **Trạng thái:** đã chốt thiết kế ([DESIGN.md](DESIGN.md)), đang làm bản đầu (MVP). Các lệnh `charter …` mô tả dưới đây là cách dùng dự kiến của bản đầu.

## Mục lục

1. [Mô hình quản lý tập trung](#1-mô-hình-quản-lý-tập-trung)
2. [Cài đặt vào dự án](#2-cài-đặt-vào-dự-án)
3. [Tài khoản GitHub của agent](#3-tài-khoản-github-của-agent)
4. [Các lệnh](#4-các-lệnh)
5. [Agent làm việc thế nào](#5-agent-làm-việc-thế-nào)
6. [Các tài liệu trong cấu trúc](#6-các-tài-liệu-trong-cấu-trúc)
7. [Quy ước tài liệu](#7-quy-ước-tài-liệu)
8. [Quyền và an toàn](#8-quyền-và-an-toàn)
9. [Nâng version và góp ý cho kit](#9-nâng-version-và-góp-ý-cho-kit)
10. [Luật không đổi](#10-luật-không-đổi)

---

## 1. Mô hình quản lý tập trung

- Mỗi dự án có **một repo tài liệu gốc**. Kit chỉ gắn vào repo này, dưới dạng **git submodule ghim tag** ở `.charter/`. **Không** gắn kit vào repo code.
- **Mọi repo code clone vào `src/`** của repo tài liệu (`src/` nằm trong `.gitignore`). Mỗi repo code vẫn là git repo riêng, có remote và nhánh riêng.
- Agent **luôn làm việc từ gốc repo tài liệu**, nên cùng lúc thấy luật, tài liệu và code của mọi repo. Mở thẳng một repo code thì agent không có luật.

```
<du-an>/                     ← repo tài liệu; agent làm việc ở đây
├── .charter/                ← charter-kit (submodule, ghim tag) — không sửa
├── charter.toml             ← cấu hình của dự án cho kit
├── AGENTS.md                ← điểm vào chung cho mọi agent
├── docs/                    ← tài liệu dự án
├── task-phases/             ← các phase triển khai
└── src/                     ← repo code (gitignore)
    ├── <repo-be>/           ← git repo riêng
    └── <repo-fe>/
```

Kit có ba lớp, sở hữu khác nhau:

| Lớp | Nằm ở | Khi nâng version kit |
|---|---|---|
| Kit: luật, vai trò, mẫu, CLI | `.charter/` | Đổi theo tag |
| Tài liệu dự án: `docs/`, `task-phases/`, `access*.md` | Repo tài liệu | **Không bị đụng**: chỉ tạo khi còn thiếu, không bao giờ ghi đè |
| Điểm vào agent: `AGENTS.md`, `CLAUDE.md`, `.claude/`… | Repo tài liệu | Sinh lại |

## 2. Cài đặt vào dự án

**Yêu cầu:** `git`, Python ≥ 3.11 (chỉ dùng thư viện chuẩn), GitHub CLI `gh`.

```bash
cd <repo-tài-liệu-của-dự-án>
git submodule add <url-repo-charter-kit> .charter
git -C .charter checkout v0.1.0
.charter/bin/charter init            # tạo charter.toml + khung tài liệu còn thiếu + AGENTS.md
.charter/bin/charter agent claude    # sinh CLAUDE.md + .claude/ (file mỏng), ghi charter.lock
```

- `init` hỏi vài câu (tên dự án, ngôn ngữ, các repo code, script trung tâm) rồi tạo `charter.toml` cùng **khung tài liệu bắt buộc**. Tài liệu theo việc (yêu cầu, spec, phase…) do agent tạo khi tới bước đó.
- Dùng nhiều agent trong cùng dự án thì chạy `charter agent` cho từng agent. Các bộ file nằm cạnh nhau và dùng chung `AGENTS.md`. Ở v0.1.x kit mới có adapter `claude`; adapter `gemini` thuộc bước 3 của lộ trình.
- Clone repo code vào `src/` theo danh sách `[[repos]]` trong `charter.toml`.

**Người khác clone dự án:**

```bash
git clone --recurse-submodules <url-repo-tài-liệu>
# hoặc, nếu đã clone mà thiếu submodule:
git submodule update --init
```

Vì kit là submodule, repo `charter-kit` phải đọc được với người clone. Kit để **public** cho lý do này; kit không chứa gì bí mật.

## 3. Tài khoản GitHub của agent

Agent cần hai kênh xác thực riêng:

| Kênh | Dùng cho | Xác thực |
|---|---|---|
| Git qua SSH | `clone`, `fetch`, `pull`, `push` | Khóa SSH (chọn theo `~/.ssh/config` và remote) |
| `gh` qua API của GitHub | Mở PR, xem trạng thái PR, `run list`, `run view` | Token của `gh`, chọn theo `GH_CONFIG_DIR` |

`git commit` không dùng kênh nào: commit chỉ ghi vào repo trên máy, đứng tên theo `GIT_AUTHOR_*` / `GIT_COMMITTER_*` (hoặc `user.name` / `user.email`).

Có **hai chế độ**, khai báo trong `charter.toml`:

| | **personal**: dùng chung tài khoản của chủ dự án | **charter**: tài khoản riêng cho agent |
|---|---|---|
| Git | Remote `origin`, khóa SSH của chủ dự án | Remote `charter-origin`, khóa SSH của tài khoản agent |
| `gh` | Thư mục cấu hình `gh` của chủ dự án | Thư mục cấu hình `gh` của tài khoản agent |
| PR đứng tên | Chủ dự án | Tài khoản agent |
| Bắt buộc approve PR | ❌ Không bật được: GitHub không cho tác giả tự approve PR của mình | ✅ Bật được |
| Quyền của agent | Toàn bộ quyền của chủ dự án | Chỉ quyền cấp cho tài khoản agent |
| Hợp với | Dự án cá nhân, chưa có tài khoản agent, muốn thiết lập nhanh | Muốn kiểm soát thật, thu hồi quyền agent độc lập |

Có thể bắt đầu ở chế độ **personal** rồi chuyển sang **charter** sau (mục 3.4). Luật và tài liệu của kit không đổi khi chuyển.

### 3.1. Lưu ý chung khi thiết lập `gh` (cả hai chế độ)

Mỗi tài khoản `gh` dùng **một thư mục cấu hình riêng** (`GH_CONFIG_DIR`). Ba điều bắt buộc:

1. **Đăng nhập kèm `--insecure-storage`.** Mặc định `gh` lưu token vào keyring của hệ thống, mà keyring dùng chung cho cả máy, không tách theo `GH_CONFIG_DIR`. Nhiều thư mục `gh` sẽ đè token của nhau: `gh auth status` vẫn hiện đúng tên tài khoản, nhưng lệnh thật lại chạy bằng token của lần đăng nhập gần nhất. Với `--insecure-storage`, token nằm trong `hosts.yml` của từng thư mục; giới hạn quyền thư mục bằng `chmod 700`.
2. **Chọn giao thức SSH** khi `gh` hỏi, và không để `gh` xác thực git bằng HTTPS. Nếu không, `gh` sẽ thêm credential helper vào `~/.gitconfig`. Kiểm tra bằng `git config --global --get-regexp '^credential'`; nếu mọi remote đều là SSH thì gỡ các dòng `gh auth git-credential`.
3. **Không đặt `GH_TOKEN` / `GITHUB_TOKEN` chung trong shell** (`~/.bashrc`…). Hai biến này được ưu tiên hơn `GH_CONFIG_DIR`, làm mọi thư mục cấu hình mất tác dụng.

Trong cấu hình của agent, đường dẫn phải ghi **tuyệt đối**. Dấu `~` không được mở rộng khi biến không đi qua shell.

### 3.2. Chế độ personal

Ví dụ: chủ dự án đã có host SSH `personal-github` cho remote `origin`, và thư mục `gh` là `~/.config/personal-gh`.

**`charter.toml`:**

```toml
[agent]
mode   = "personal"
remote = "origin"
```

**Bước 1. Đăng nhập `gh` của chủ dự án** (nếu chưa làm theo mục 3.1):

```bash
GH_CONFIG_DIR=~/.config/personal-gh gh auth login --insecure-storage
chmod 700 ~/.config/personal-gh
```

**Bước 2. Khối `env` trong `access.local.md`** (file gitignore):

```env
GH_CONFIG_DIR=/home/<user>/.config/personal-gh
GIT_AUTHOR_NAME=<tên của bạn> (agent)
GIT_AUTHOR_EMAIL=<email của bạn>
GIT_COMMITTER_NAME=<tên của bạn> (agent)
GIT_COMMITTER_EMAIL=<email của bạn>
```

Giữ email để GitHub vẫn gắn commit với tài khoản của bạn; thêm `(agent)` vào tên để phân biệt commit của agent với commit của bạn. Repo public thì ai cũng thấy email trong commit; có thể dùng email noreply của GitHub (Settings → Emails).

**Bước 3. Sinh cấu hình agent:** `charter agent claude` đọc khối `env` và ghi vào khóa `env` của `.claude/settings.local.json` (gitignore). Nhờ vậy mọi lệnh agent chạy đều dùng đúng các biến này, không phụ thuộc agent nhớ gõ tiền tố. Chạy lại lệnh này chỉ cập nhật khóa `env`; quyền riêng theo máy đặt trong `.claude/settings.local.json` được giữ nguyên. `.claude/settings.json` là file sinh, không sửa tay; quyền chung cho cả dự án ngoài phần kit sinh chưa hỗ trợ.

**Bước 4. Branch protection** cho nhánh nền (`develop` / `main`):
- bắt buộc qua PR, **số approve yêu cầu = 0**;
- **không cho vượt**, kể cả admin.

Như vậy agent (đang có quyền của bạn) không push thẳng lên nhánh nền được: mọi thay đổi phải qua PR, và chỉ vào nhánh khi bạn bấm merge.

**Bước 5. Kiểm tra** (agent cũng chạy ở đầu mỗi phiên):

```bash
gh api user --jq .login     # phải là tài khoản của bạn
ssh -T personal-github      # "Hi <tài khoản của bạn>!"
git var GIT_AUTHOR_IDENT    # "<tên của bạn> (agent) <email> …"
```

### 3.3. Chế độ charter

Ví dụ tài khoản agent tên `<org>-charter`.

**`charter.toml`:**

```toml
[agent]
mode   = "charter"
remote = "charter-origin"
```

**Bước 1. Trên GitHub**
- Tạo tài khoản `<org>-charter`. Mời vào org (hoặc thêm làm collaborator) với quyền **Write** trên các repo của dự án; không cấp Admin.
- Branch protection cho nhánh nền: bắt buộc qua PR, **cần 1 approve**, không cho vượt.

**Bước 2. Khóa SSH của agent**

```bash
ssh-keygen -t ed25519 -f ~/.ssh/charter_ed25519 -C "<org>-charter"
```

Thêm nội dung `~/.ssh/charter_ed25519.pub` vào tài khoản `<org>-charter` (Settings → SSH keys). Sau đó thêm host alias vào `~/.ssh/config`:

```
Host charter-github
  HostName github.com
  User git
  IdentityFile ~/.ssh/charter_ed25519
  IdentitiesOnly yes
```

Khối host của bạn cũng nên có `IdentitiesOnly yes` để hai khóa không lẫn nhau.

**Bước 3. Remote `charter-origin`** cho mọi repo trong `src/`; `origin` của bạn giữ nguyên:

```bash
git -C src/<repo> remote add charter-origin charter-github:<org>/<repo>.git
```

(`charter agent` có thể tự thêm cho mọi repo khai báo trong `charter.toml`.)

**Bước 4. `gh` của agent**

```bash
GH_CONFIG_DIR=~/.config/charter-gh gh auth login --insecure-storage
chmod 700 ~/.config/charter-gh
```

Nên dùng token fine-grained, chỉ trên repo của dự án: *Pull requests* đọc/ghi, *Actions* đọc, *Contents* đọc.

**Bước 5. Khối `env` trong `access.local.md`**, rồi chạy `charter agent claude`:

```env
GH_CONFIG_DIR=/home/<user>/.config/charter-gh
GIT_AUTHOR_NAME=<org>-charter
GIT_AUTHOR_EMAIL=<email noreply của tài khoản agent>
GIT_COMMITTER_NAME=<org>-charter
GIT_COMMITTER_EMAIL=<email noreply của tài khoản agent>
```

**Bước 6. Kiểm tra**

```bash
gh api user --jq .login     # "<org>-charter"
ssh -T charter-github       # "Hi <org>-charter!"
git var GIT_AUTHOR_IDENT    # "<org>-charter <email> …"
```

**Khi làm việc:**

| Việc | Chủ dự án | Agent |
|---|---|---|
| Lấy code | `git pull` (origin) | `git fetch` qua `origin` hoặc `charter-origin` |
| Push | `git push` (origin) | `git push charter-origin phase-<NN>/…` |
| PR / Actions | `gh` với thư mục của bạn | `gh pr create -R <org>/<repo> --head phase-<NN>/…`; `gh run list -R <org>/<repo>` |

Luôn ghi `-R <org>/<repo>`, vì repo có hai remote cùng trỏ một repo GitHub và `gh` có thể hỏi lại nên dùng remote nào.

### 3.4. Chuyển từ personal sang charter

1. Làm bước 1 – 4 của mục 3.3.
2. Sửa `charter.toml`: `mode = "charter"`, `remote = "charter-origin"`.
3. Thay khối `env` trong `access.local.md` theo bước 5 của mục 3.3, rồi chạy lại `charter agent <tên>`.
4. Đổi branch protection từ 0 approve sang 1 approve.
5. Chạy lại phần kiểm tra.

Cập nhật `access.md` (có commit) để ghi chế độ mới. Không có tài liệu hay luật nào khác phải sửa.

## 4. Các lệnh

Chạy từ gốc repo tài liệu: `.charter/bin/charter <lệnh>`.

| Lệnh | Làm gì |
|---|---|
| `init` | Tạo `charter.toml`, khung tài liệu bắt buộc còn thiếu, mục `.gitignore`, `AGENTS.md`, rồi chạy `index`. Không ghi đè tài liệu đã có; chạy lại thì sinh lại `AGENTS.md` |
| `agent <claude>` | Bật một agent: sinh file mỏng (file điểm vào nạp `AGENTS.md`, khai báo sub-agent, settings), ghi biến môi trường của agent vào cấu hình local, ghi `charter.lock` |
| `sync` | Sau khi nâng version kit: đối chiếu manifest, sinh lại `AGENTS.md` và file mỏng, xóa file thừa, báo thay đổi luật. **Chưa có ở v0.1.x** (bước 3 của lộ trình); tạm thời chạy lại `init` và `agent <tên>` |
| `check` | Kiểm tra: `.charter/` sạch và khớp tag; đủ tài liệu bắt buộc; tài liệu khuôn cứng đúng cấu trúc; dòng Cập nhật khớp Lịch sử; link không hỏng; mã luật còn tồn tại; không có secret; `*.local.md`, `src/` được gitignore; file sinh không bị sửa tay; mục lục đã cập nhật; commit có vai trò chỉ đổi file thuộc quyền vai trò đó, gồm cả `[owners]` của dự án (mặc định xét commit chưa push, hoặc `--since <ref>`) |
| `index` | Sinh mục lục (yêu cầu, spec, phase): trạng thái, phase của từng yêu cầu, trạng thái mốc, vấn đề chưa đóng, ràng buộc đang hiệu lực, góp ý cho quy trình |

## 5. Agent làm việc thế nào

### 5.1. Quy trình và cổng duyệt

| # | Bước | Vai trò | Kết quả | Chủ dự án |
|---|---|---|---|---|
| 1 | Nhận yêu cầu | `orchestrator` | Yêu cầu `REQ-<NNNN>` (nguyên văn) | — |
| 2 | Đặc tả | `spec-writer` | `SPEC-<NNNN>` (+ prototype, contract đề xuất) | ⛔ duyệt spec |
| 3 | Lập kế hoạch | `planner` | `phase.md`: spec nào, DoD đo được, các mốc | ⛔ duyệt phase |
| 4 | Triển khai từng mốc | `implementer` | Code trên nhánh của mốc, file mốc, tài liệu cập nhật, kiểm thử local; checkpoint khi cần chọn phương án kỹ thuật | ⛔ duyệt checkpoint (nếu có) |
| 5 | Review | `reviewer` | Đối chiếu với spec, kế hoạch, quy ước; chưa sạch thì trả về | — |
| 6 | PR | `orchestrator` | PR ở mỗi repo bị đổi | ⛔ approve / merge |
| 6b | Kiểm trên dev | `tester` | Kiểm mốc trên dev sau khi CD deploy | — |
| 7 | Kiểm thử phase | `tester` | `test.md`: hồi quy + mọi ca DoD + đối chiếu yêu cầu | — |
| 8 | Tổng kết | `planner` | `summary.md` | ⛔ duyệt tổng kết |

Bước 4 → 6b lặp lại cho từng mốc. Mốc sau bắt đầu được khi PR mốc trước chưa merge. Agent **không bao giờ tự merge**.

- Vai trò có công cụ chạy lệnh (`implementer`, `reviewer`, `tester`) tự commit phần của mình; `orchestrator` commit hộ `spec-writer` và `planner`.
- Ghi chép sau merge (trạng thái mốc, kết quả kiểm trên dev, dòng *Vấn đề*) gộp vào nhánh `phase-<NN>/dev` với một PR mở sẵn, bạn merge lúc tiện; đóng phase (`test.md`, `summary.md`) trên `phase-<NN>/close`.
- Chỉ `orchestrator` mở PR, ở mọi repo, kể cả repo tài liệu.
- Tài liệu cần duyệt: bạn duyệt nội dung trong chat → vai trò chủ điền ô *Duyệt* → `orchestrator` mở PR → bạn merge.

### 5.2. Ba tầng kiểm thử

| Tầng | Khi nào | Ai |
|---|---|---|
| Local | Trước review | `implementer` (kể cả luồng E2E, không bỏ qua với lý do "đã có unit test") |
| Dev theo mốc | Sau merge, khi CD thành công và dev chạy đúng commit vừa merge | `tester` |
| Dev cuối phase | Mọi mốc đã kiểm trên dev | `tester` |

### 5.3. Vai trò

| Vai trò | Làm chủ |
|---|---|
| `orchestrator` (agent chính) | Không làm chủ tài liệu nào ngoài mục *Vấn đề*. Nhận mọi đầu vào, phân loại vấn đề, định tuyến tới đúng vai trò, giữ cổng duyệt, mở PR, báo cáo |
| `spec-writer` | Yêu cầu, spec, prototype, thuật ngữ |
| `planner` | `phase.md`, `summary.md`, backlog, quy trình phát hành |
| `implementer` | Code, checkpoint, contract, tài liệu kỹ thuật, phần triển khai trong file mốc |
| `reviewer` | Mục *Kết quả review* trong file mốc |
| `tester` | `test.md`, bộ hồi quy, mục *Kiểm trên dev* trong file mốc |

Mỗi tài liệu (hoặc mục) có **đúng một vai trò làm chủ**. Vai trò khác thấy cần sửa thì ghi đề xuất vào chỗ của mình, `orchestrator` chuyển cho chủ.

### 5.4. Khi có vấn đề

Vấn đề sau khi tài liệu đã chốt (khi triển khai, review, CI/CD, kiểm thử) được `orchestrator` cấp mã `ISS-<NN>-<k>`. `orchestrator` **đối chiếu trước, sửa sau**: xác định thực tế lệch với tài liệu nào (môi trường, ca kiểm thử, code, spec, kế hoạch, thiết kế, phạm vi), rồi định tuyến theo thứ tự cố định:

```
spec-writer → planner → implementer (checkpoint nếu cần) → implementer (code) → reviewer → PR → tester
```

Bỏ qua bước không bị ảnh hưởng, nhưng không đi ngược. Mỗi bước có tài liệu thay đổi thì có cổng duyệt của bước đó. Chi tiết: [DESIGN.md](DESIGN.md) mục 6.

## 6. Các tài liệu trong cấu trúc

**Loại:**
- **Duyệt:** có bảng đầu + Lịch sử, chủ dự án duyệt.
- **Sống:** chỉ ghi nội dung đã chốt.
- **Nhật ký:** ghi thêm, chia mục theo vai trò.
- **Sinh:** CLI tạo, không sửa tay.

**Khuôn:**
- **Cứng:** cùng cấu trúc ở mọi dự án.
- **Mở:** tự sắp xếp theo công nghệ, chỉ bắt buộc nội dung tối thiểu.

| Tài liệu | Loại | Khuôn | Dùng để | Chủ | Khi nào |
|---|---|---|---|---|---|
| `.charter/` | — | — | Bản kit đã ghim tag | Kit | Chỉ khi nâng version |
| `charter.toml` | Cấu hình | — | Version kit, mã tài liệu → đường dẫn, repo code, chế độ tài khoản agent, script trung tâm, đường dẫn ngoài tài liệu của vai trò (`[owners]`, xem dưới bảng) | Chủ dự án | `init`; khi đổi cấu hình |
| `charter.lock` | Sinh | — | File kit đã sinh + hash, agent đã bật | CLI | Mỗi lần sinh lại |
| `AGENTS.md` | Sinh | — | Điểm vào chung cho mọi agent: thứ tự đọc, bảng mã tài liệu, vai trò | CLI | `init`, `sync` |
| `CLAUDE.md`, `.claude/`, `GEMINI.md`, `.gemini/` | Sinh | — | File mỏng theo định dạng từng agent, trỏ về `.charter/` | CLI | `agent`, `sync` |
| `access.md` | Sống | Cứng | Ma trận quyền theo môi trường; chế độ tài khoản agent; host, tài khoản dùng cho việc gì (không có giá trị bí mật) | Chủ dự án | Đổi môi trường, tài khoản |
| `access.local.md` | Sống (gitignore) | Cứng | Giá trị bí mật, thông tin phụ thuộc máy, khối `env` của agent | Chủ dự án | Khi cấp / đổi |
| `docs/requirements/REQ-*.md` | Duyệt | Cứng | Nguyên văn yêu cầu + đối chiếu từng ý với spec | `spec-writer` | Nhận yêu cầu; khi bổ sung |
| `docs/specs/SPEC-*.md` | Duyệt | Cứng | Nghiệp vụ một mảng: luật, luồng, contract đề xuất | `spec-writer` | Soạn mới; khi làm rõ |
| `docs/prototypes/SPEC-*/` | Theo spec | — | Giao diện mẫu (tùy chọn) | `spec-writer` | Cùng spec |
| `docs/contracts/<service>.md` | Sống | Cứng | API / event hiện hành của một service, cột *Dùng ở* | `implementer` | Khi mốc làm xong thay đổi API |
| `docs/contracts/errors.md` | Sống | Cứng | Mã lỗi dùng chung | `implementer` | Thêm / đổi mã lỗi |
| `docs/architecture.md` | Sống | Mở | Thành phần hệ thống, cách giao tiếp, xác thực, dữ liệu, quy ước chung | `implementer` | Khi chốt thay đổi kiến trúc |
| `docs/repositories/<repo>.md` | Sống | Cứng | Bên trong một repo: cấu trúc, dữ liệu, cấu hình, quy ước code | `implementer` | Khi repo thay đổi |
| `docs/development.md` | Sống | Mở | Công cụ, lấy code, chạy local, chạy test | `implementer` | Đổi cách chạy local |
| `docs/deployment.md` | Sống | Mở | Môi trường, hạ tầng, CI/CD, cách xác nhận phiên bản đang chạy, tên secret, script trung tâm, tác vụ định kỳ | `implementer` | Đổi hạ tầng / triển khai |
| `docs/release.md` | Sống | Mở | Đánh phiên bản, thứ tự deploy, migration, rollback | `planner` | Đổi quy trình |
| `docs/releases/<version>.md` | Duyệt | Cứng | Ghi chú một lần phát hành (tùy chọn, từ lần phát hành đầu) | `planner` | Mỗi lần phát hành |
| `docs/operations.md` | Sống | Mở | Thao tác quản trị, xử lý sự cố đã biết | `implementer` | Thêm thao tác / sự cố |
| `docs/glossary.md` | Sống | Cứng | Thuật ngữ. Mỗi bảng bắt đầu bằng `Tiếng Việt \| English \| Mã`, sau đó được thêm cột; được chia mục `##` theo nhóm | `spec-writer` | Có thuật ngữ mới |
| `*/README.md` (requirements, specs, task-phases) | Sinh | — | Mục lục, trạng thái, vấn đề chưa đóng, góp ý cho quy trình. README viết tay có sẵn ở đây thì kit không ghi đè: chuyển nội dung đi trước | `charter index` | Khi tài liệu duyệt thay đổi |
| `task-phases/backlog.md` | Sống | Cứng | Việc phát hiện nhưng chưa làm | `planner` | Khi phát hiện; khi phase nhận việc |
| `task-phases/decisions.md` | Sống (chỉ ghi thêm) | Cứng | Mục lục quyết định `D-<NNN>`: nguồn, *Hiệu lực* / *Thay bởi* | Vai trò làm chủ tài liệu nguồn | Mỗi quyết định |
| `task-phases/phase-NN/phase.md` | Duyệt | Cứng | Kế hoạch: mục tiêu, DoD, phạm vi, danh sách mốc | `planner` | Lập kế hoạch; khi đổi phạm vi |
| `task-phases/phase-NN/m<k>-*.md` | Nhật ký | Cứng | File mốc: triển khai, vướng mắc, kiểm thử local, review, kiểm trên dev, vấn đề | Theo mục | Tạo khi mốc bắt đầu |
| `task-phases/phase-NN/cp-*.md` | Duyệt | Cứng | Checkpoint: chọn phương án kỹ thuật cho một mốc (tùy chọn) | `implementer` | Khi cần chọn phương án |
| `task-phases/phase-NN/test.md` | Kết quả | Cứng | Kiểm thử cuối phase | `tester` (mục *Vấn đề*: `orchestrator`) | Cuối phase |
| `task-phases/phase-NN/summary.md` | Duyệt | Cứng | Tổng kết: DoD, khác so với ban đầu, lỗi, tồn đọng, góp ý cho quy trình | `planner` | Kết thúc phase |
| `tests/` | Code | — | Bộ kiểm thử hồi quy (tùy chọn) | `tester` | Khi luồng chính thay đổi |
| `src/<repo>/` | Code (gitignore) | — | Các repo code | `implementer` | Theo mốc, qua nhánh + PR |

**Đường dẫn ngoài tài liệu.** Repo tài liệu có thư mục khác (ví dụ `infrastructure/`, `scripts/`) thì dự án tự khai báo vai trò được sửa trong `charter.toml`:

```toml
[owners]
implementer = ["infrastructure/", "scripts/"]
```

Bảng này cộng thêm vào quyền mặc định của kit, không thay thế; `charter check` dùng khi đối chiếu commit. Không được khai báo `.charter/`, `charter.toml`, `access.md`, `access.local.md`, hay đường dẫn chồng lên thư mục / file tài liệu trong `[docs]` (ví dụ `docs/`, `docs/specs/`, `tests/`).

## 7. Quy ước tài liệu

- **Mã định danh** dùng để link chéo: `REQ-0001` · `SPEC-0001` · `PH-01` · `PH-01/M2` · `CP-01-1` · `ISS-01-3` · `D-001`. Mã không bao giờ dùng lại.
- **Tên file** ASCII kebab-case có mã ở đầu, ví dụ `SPEC-0005-caro-gameplay.md`; nội dung theo ngôn ngữ dự án, còn tên mục và bảng đầu của mẫu cố định tiếng Việt.
- **Bảng đầu** của tài liệu duyệt luôn có **Trạng thái**, **Tạo**, **Duyệt**, **Cập nhật**. Dòng Cập nhật / Duyệt có dạng `<ngày> · <nguồn> — <đổi gì>`.
- **Lịch sử** ở cuối tài liệu chỉ ghi thêm. Dòng Cập nhật ở đầu luôn trùng dòng cuối của Lịch sử. **Ngày Cập nhật mới hơn ngày Duyệt nghĩa là có phần đang chờ duyệt.**
- **Không xóa** tài liệu duyệt và nhật ký; chỉ đổi trạng thái (`Hủy`, `Ngừng dùng`, `Thay bởi …`) kèm lý do.
- **Một nội dung chỉ ở một chỗ**; chỗ khác thì link tới.
- **Tối thiểu:** tài liệu chỉ tạo khi bước tương ứng thật sự xảy ra; mục không phát sinh thì không ghi.

## 8. Quyền và an toàn

- `access.md` là ma trận **môi trường × hành động** (*được làm* / *phải hỏi* / *cấm*). Hành động không có trong ma trận thì mặc định *phải hỏi*.
- Không có secret trong file có commit. Giá trị bí mật chỉ ở `*.local.md` (gitignore); `charter check` quét secret.
- Agent chỉ push lên nhánh làm việc (`phase-<NN>/…`, `req-<NNNN>-<slug>`) qua remote khai báo trong `charter.toml`; không push nhánh nền, không merge.
- `.charter/` **cấm ghi** với mọi vai trò trong dự án.
- `orchestrator` kiểm định danh (tài khoản `gh`, khóa SSH, tên commit) ở đầu mỗi phiên; sai thì dừng và báo chủ dự án.

## 9. Nâng version và góp ý cho kit

**Nâng version trong dự án:**

```bash
git -C .charter checkout v0.2.0
.charter/bin/charter sync
```

Ở v0.1.x chưa có `sync`: sau khi checkout tag mới, sửa `kit_version` trong `charter.toml` thành version mới (`init` giữ nguyên `charter.toml` đã có), rồi chạy lại `charter init`, `charter agent <tên>` và `charter check`.

Kết quả gom vào một PR của dự án. Quy ước version:
- **patch:** sửa câu chữ;
- **minor:** thêm luật / tài liệu, tương thích ngược (có bí danh cho mã cũ);
- **major:** đổi cấu trúc; `sync` dừng và yêu cầu migration trước.

**Góp ý cho kit:** agent của dự án **không bao giờ sửa kit**.
- Gặp vấn đề do luật của kit (thiếu, không hợp lý, mơ hồ, mâu thuẫn, thừa) thì vấn đề vẫn được xử lý cho dự án, và ISS được gắn nhãn **Quy trình**.
- Cuối phase, các góp ý được gom vào mục *Góp ý cho quy trình* trong `summary.md`.
- Chủ dự án chọn góp ý đáng xử lý, rồi tinh chỉnh kit trong **một phiên riêng mở tại repo `charter-kit`**: PR → tag version mới → `CHANGELOG.md` ghi góp ý nguồn.

## 10. Luật không đổi

1. Không sửa `.charter/` trong dự án.
2. Không sửa tay `AGENTS.md`, `CLAUDE.md`, `.claude/`…, trừ `.claude/settings.local.json` (quyền riêng theo máy; agent chỉ quản khóa `env`) (sinh lại bằng `charter init` / `charter agent <tên>`; từ khi có `sync` thì chạy `charter sync`).
3. `charter init` không ghi đè tài liệu đã có.
4. Agent không tự merge.
5. Không có secret trong file có commit.

---

Thiết kế chi tiết: [DESIGN.md](DESIGN.md).
