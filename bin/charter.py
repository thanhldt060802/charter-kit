"""CLI charter-kit (DESIGN mục 12). Chỉ dùng thư viện chuẩn Python >= 3.11."""

import hashlib
import json
import re
import shutil
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

KIT = Path(__file__).resolve().parent.parent
ROOT = Path.cwd()
MANIFEST = tomllib.loads((KIT / "manifest.toml").read_text(encoding="utf-8"))
VERSION = MANIFEST["version"]
CONFIG = ROOT / "charter.toml"
LOCK = ROOT / "charter.lock"
GITIGNORE_INIT = ["src/", "*.local.md"]


# ---------- tiện ích chung ----------

def say(msg):
    print(msg)


def fail(msg):
    print(f"charter: {msg}", file=sys.stderr)
    sys.exit(1)


def ask(question, default=""):
    hint = f" [{default}]" if default else ""
    try:
        answer = input(f"{question}{hint}: ").strip()
    except EOFError:
        answer = ""
    return answer or default


def render(text, values):
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def sha256(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def toml_str(value):
    return json.dumps(value, ensure_ascii=False)


def load_config():
    if not CONFIG.exists():
        fail("chưa có charter.toml; chạy `charter init` trước")
    return tomllib.loads(CONFIG.read_text(encoding="utf-8"))


def roles():
    """Đọc bảng khai báo đầu mỗi file vai trò trong agents/."""
    result = []
    for path in sorted((KIT / "agents").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        desc = re.search(r"^\| \*\*Mô tả\*\* \| (.+?) \|$", text, re.M)
        tools = re.search(r"^\| \*\*Công cụ\*\* \| (.+?) \|$", text, re.M)
        if not desc or not tools:
            fail(f"thiếu khai báo Mô tả / Công cụ trong agents/{path.name}")
        result.append({
            "name": path.stem,
            "description": desc.group(1).strip(),
            "tools": re.findall(r"`([a-z]+)`", tools.group(1)),
        })
    return result


def add_gitignore(entries):
    path = ROOT / ".gitignore"
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    added = [e for e in entries if e not in lines]
    if added:
        path.write_text("\n".join(lines + added) + "\n", encoding="utf-8")
        say(f"  .gitignore: thêm {', '.join(added)}")


# ---------- charter.lock ----------

def read_lock():
    if LOCK.exists():
        return tomllib.loads(LOCK.read_text(encoding="utf-8"))
    return {"kit_version": VERSION, "agents": [], "files": {}}


def write_lock(lock):
    out = [
        "# Sinh bởi charter-kit — không sửa tay. File do kit sinh, kèm hash và version kit đã sinh.",
        f"kit_version = {toml_str(VERSION)}",
        "agents = [" + ", ".join(toml_str(a) for a in sorted(lock["agents"])) + "]",
        "",
    ]
    for name in sorted(lock["files"]):
        entry = lock["files"][name]
        out += [
            f"[files.{toml_str(name)}]",
            f"hash = {toml_str(entry['hash'])}",
            f"kit_version = {toml_str(entry['kit_version'])}",
            "",
        ]
    LOCK.write_text("\n".join(out), encoding="utf-8")


def write_generated(rel, content, lock):
    """Ghi file sinh. File đã bị sửa tay (hash lệch charter.lock) thì lưu .bak và báo trước khi ghi."""
    path = ROOT / rel
    data = content.encode("utf-8")
    if path.exists():
        old = path.read_bytes()
        known = lock["files"].get(rel, {}).get("hash")
        if old != data and sha256(old) != known:
            shutil.copyfile(path, path.with_name(path.name + ".bak"))
            say(f"  ! {rel} bị sửa tay hoặc không do kit sinh: đã lưu {rel}.bak")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    lock["files"][rel] = {"hash": sha256(data), "kit_version": VERSION}
    say(f"  sinh {rel}")


def merge_local(rel, content, lock):
    """File local (gitignore, phụ thuộc máy): chỉ cập nhật các khóa kit quản, giữ khóa khác; không ghi vào charter.lock."""
    path = ROOT / rel
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    data.update(json.loads(content))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lock["files"].pop(rel, None)
    say(f"  cập nhật {rel} (khóa: {', '.join(json.loads(content))})")


# ---------- init ----------

def ask_config():
    say("Tạo charter.toml (Enter để nhận giá trị mặc định).")
    name = ask("Tên dự án", ROOT.name)
    language = ask("Ngôn ngữ tài liệu", "vi")
    repos = []
    while True:
        repo = ask("Repo code (tên; Enter để xong)")
        if not repo:
            break
        branch = ask(f"  Nhánh nền của {repo}", "develop")
        repos.append({"name": repo, "path": f"src/{repo}", "base_branch": branch})
    central = ask("Script trung tâm (đường dẫn trong repo; Enter nếu chưa có)")

    out = [
        f"project = {toml_str(name)}",
        f"kit_version = {toml_str(VERSION)}",
        f"language = {toml_str(language)}",
        f"central_script = {toml_str(central)}",
        "",
        "[agent]",
        'mode   = "personal"         # "personal" | "charter" (DESIGN mục 10.1)',
        'remote = "origin"           # "origin" (personal) | "charter-origin" (charter)',
        "",
        "[docs]",
    ]
    width = max(len(c) for c in MANIFEST["docs"])
    for code, doc in MANIFEST["docs"].items():
        out.append(f"{code.ljust(width)} = {toml_str(doc['default'])}")
    for repo in repos:
        out += [
            "",
            "[[repos]]",
            f"name = {toml_str(repo['name'])}",
            f"path = {toml_str(repo['path'])}",
            f"base_branch = {toml_str(repo['base_branch'])}",
        ]
    CONFIG.write_text("\n".join(out) + "\n", encoding="utf-8")
    say("  tạo charter.toml")


def copy_template(template, target, values=None):
    """Tạo tài liệu từ mẫu nếu chưa có; không ghi đè."""
    path = ROOT / target
    if path.exists():
        return
    text = (KIT / "templates" / template).read_text(encoding="utf-8")
    if values:
        for old, new in values.items():
            text = text.replace(old, new)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    say(f"  tạo {target}")


def make_dir(target):
    path = ROOT / target
    if not path.exists():
        path.mkdir(parents=True)
        say(f"  tạo {target}")
    return path


def keep_empty(dirs):
    """Thư mục bắt buộc còn rỗng sau khi tạo khung: thêm .gitkeep để git theo dõi."""
    for path in dirs:
        if not any(path.iterdir()):
            (path / ".gitkeep").touch()


def agents_md(config, lock):
    docs = config.get("docs", {})
    docs_rows = ["| Mã | Đường dẫn |", "|---|---|"]
    docs_rows += [f"| `doc:{code}` | `{path}` |" for code, path in docs.items()]
    role_rows = ["| Vai trò | Mô tả | File |", "|---|---|---|"]
    role_rows += [
        f"| `{r['name']}` | {r['description']} | `.charter/agents/{r['name']}.md` |" for r in roles()
    ]
    text = render((KIT / "templates" / "AGENTS.md").read_text(encoding="utf-8"), {
        "kit_version": VERSION,
        "project_name": config.get("project", ROOT.name),
        "docs_table": "\n".join(docs_rows),
        "roles_table": "\n".join(role_rows),
    })
    write_generated("AGENTS.md", text, lock)


def cmd_init(args):
    if CONFIG.exists():
        say("charter.toml đã có: giữ nguyên.")
    else:
        ask_config()
    config = load_config()
    check_owners_config(config, fail_now=True)
    guard_indexes(config)
    docs = config.get("docs", {})

    say("Khung tài liệu bắt buộc (chỉ tạo phần còn thiếu):")
    dirs = []
    for code, doc in MANIFEST["docs"].items():
        if not doc["required"]:
            continue
        target = docs.get(code, doc["default"])
        if doc["shape"] == "thư mục":
            dirs.append(make_dir(target))
            if code == "repositories":
                for repo in config.get("repos", []):
                    copy_template(doc["template"], f"{target}{repo['name']}.md", {"<repo>": repo["name"]})
        else:
            copy_template(doc["template"], target)
    access = Path(docs.get("access", MANIFEST["docs"]["access"]["default"]))
    copy_template(MANIFEST["task_templates"]["access_local"],
                  str(access.with_name(access.stem + ".local.md")))

    keep_empty(dirs)
    add_gitignore(GITIGNORE_INIT)

    lock = read_lock()
    agents_md(config, lock)
    write_lock(lock)
    cmd_index([])
    say("Xong. Bật agent: .charter/bin/charter agent claude")


# ---------- agent ----------

def env_block(config):
    """Đọc khối env trong access.local.md; bỏ dòng còn giá trị mẫu <...>."""
    access = Path(config.get("docs", {}).get("access", "access.md"))
    path = ROOT / access.with_name(access.stem + ".local.md")
    if not path.exists():
        return {}
    match = re.search(r"```env\n(.*?)```", path.read_text(encoding="utf-8"), re.S)
    env = {}
    for line in (match.group(1).splitlines() if match else []):
        if "=" not in line or line.lstrip().startswith("#"):
            continue
        key, value = line.split("=", 1)
        if value.strip() and "<" not in value:
            env[key.strip()] = value.strip()
    return env


def cmd_agent(args):
    if len(args) != 1:
        fail("cách dùng: charter agent <tên>")
    name = args[0]
    adapter_dir = KIT / "adapters" / name
    if not (adapter_dir / "adapter.toml").exists():
        fail(f"kit chưa có adapter `{name}`")
    if not (ROOT / "AGENTS.md").exists():
        fail("chưa có AGENTS.md; chạy `charter init` trước")
    adapter = tomllib.loads((adapter_dir / "adapter.toml").read_text(encoding="utf-8"))
    config = load_config()
    lock = read_lock()
    env = env_block(config)
    say(f"Bật agent {name}:")
    ignore = []
    for spec in adapter["files"]:
        template = (adapter_dir / spec["template"]).read_text(encoding="utf-8")
        if spec.get("per_role"):
            for role in roles():
                if role["name"] in spec.get("skip", []):
                    continue
                tools = [t for group in role["tools"] for t in adapter["tools"][group]]
                text = render(template, {
                    "kit_version": VERSION,
                    "name": role["name"],
                    "description": role["description"],
                    "tools": ", ".join(tools),
                })
                write_generated(spec["target"].format(name=role["name"]), text, lock)
            continue
        values = {"kit_version": VERSION, "env": json.dumps(env, ensure_ascii=False, indent=4).replace("\n", "\n  ")}
        if spec.get("gitignore"):
            merge_local(spec["target"], render(template, values), lock)
            ignore.append(spec["target"])
        else:
            write_generated(spec["target"], render(template, values), lock)
    if ignore:
        add_gitignore(ignore)
    if name not in lock["agents"]:
        lock["agents"].append(name)
    write_lock(lock)
    if not env:
        say("  ! khối env trong access.local.md chưa điền: env của agent đang rỗng (DESIGN mục 10.1)")


# ---------- đọc tài liệu markdown ----------

ROW = re.compile(r"^\|(.*)\|\s*$")


def cells(line):
    return [c.strip() for c in ROW.match(line).group(1).split("|")]


def parse_md(text):
    """Tiêu đề, bảng đầu (dòng **Khóa**), tên các mục ##, bảng của từng mục (bảng đầu tiên trong mục)."""
    lines = text.splitlines()
    title, header, sections, tables = "", {}, [], {}
    current, in_comment, in_code = None, False, False
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            in_code = not in_code
        if not in_code:
            if "<!--" in line and "-->" not in line.split("<!--", 1)[1]:
                in_comment = True
            elif in_comment and "-->" in line:
                in_comment = False
                i += 1
                continue
        if in_comment or in_code:
            i += 1
            continue
        if line.startswith("# ") and not title:
            title = line[2:].strip()
        elif line.startswith("## "):
            current = line[3:].strip()
            sections.append(current)
        elif ROW.match(line):
            row = cells(line)
            key = re.fullmatch(r"\*\*(.+)\*\*", row[0])
            if current is None and key and len(row) >= 2:
                header[key.group(1)] = row[1]
            elif current is not None and current not in tables:
                rows = []
                while i < len(lines) and ROW.match(lines[i]):
                    rows.append(cells(lines[i]))
                    i += 1
                body = [r for r in rows[2:] if not all(re.fullmatch(r"-+", c) for c in r)]
                tables[current] = {"columns": rows[0], "rows": body}
                continue
        i += 1
    return {"title": title, "header": header, "sections": sections, "tables": tables}


def read_md(path):
    return parse_md(path.read_text(encoding="utf-8"))


def table_dicts(doc, section):
    table = doc["tables"].get(section)
    if not table:
        return []
    return [dict(zip(table["columns"], r)) for r in table["rows"]]


def doc_path(config, code):
    return ROOT / config.get("docs", {}).get(code, MANIFEST["docs"][code]["default"])


def name_of(title, code):
    return title.split("—", 1)[1].strip() if "—" in title else title.replace(code, "").strip()


def is_real(value, pattern):
    return re.fullmatch(pattern, value or "") is not None


# ---------- index ----------

CLOSED_ISS = {"Đã kiểm", "Chuyển Backlog", "Không phải lỗi"}
INACTIVE = ("Hủy", "Ngừng dùng", "Trùng với", "Thay bởi", "Từ chối")


def generated_line(cmd):
    return f"<!-- Sinh bởi charter-kit v{VERSION} — không sửa tay, chạy `charter {cmd}` -->"


def md_table(columns, rows):
    out = ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


def grouped(title, columns, active, inactive, empty):
    out = [generated_line("index"), f"# {title}", ""]
    out += md_table(columns, active) if active else [empty]
    if inactive:
        out += ["", "## Đã hủy / ngừng dùng", ""] + md_table(columns, inactive)
    return "\n".join(out) + "\n"


def load_specs(config):
    specs = {}
    folder = doc_path(config, "specs")
    for path in sorted(folder.glob("SPEC-*.md")):
        doc = read_md(path)
        code = path.name.split("-")[0] + "-" + path.name.split("-")[1]
        specs[code] = {"path": path, "doc": doc}
    return specs


def index_requirements(config, specs):
    folder = doc_path(config, "requirements")
    active, inactive = [], []
    for path in sorted(folder.glob("REQ-*.md")):
        doc = read_md(path)
        code = "-".join(path.name.split("-")[:2])
        status = doc["header"].get("Trạng thái", "")
        spec_codes = re.findall(r"SPEC-\d+", doc["header"].get("Spec", ""))
        phases = []
        for s in spec_codes:
            for ph in re.findall(r"PH-\d+", specs.get(s, {}).get("doc", {}).get("header", {}).get("Triển khai ở", "")):
                if ph not in phases:
                    phases.append(ph)
        row = [f"[{code}]({path.name})", name_of(doc["title"], code), status,
               ", ".join(spec_codes) or "—", ", ".join(phases) or "—"]
        (inactive if status.startswith(INACTIVE) else active).append(row)
    return folder / "README.md", grouped("Yêu cầu", ["REQ", "Tên", "Trạng thái", "Spec", "Phase"],
                                         active, inactive, "Chưa có yêu cầu.")


def index_specs(config, specs):
    folder = doc_path(config, "specs")
    active, inactive = [], []
    for code, spec in specs.items():
        h = spec["doc"]["header"]
        row = [f"[{code}]({spec['path'].name})", name_of(spec["doc"]["title"], code), h.get("Trạng thái", ""),
               h.get("Triển khai ở", "—") or "—", h.get("Cập nhật", "")]
        (inactive if row[2].startswith(INACTIVE) else active).append(row)
    return folder / "README.md", grouped("Spec", ["SPEC", "Tên", "Trạng thái", "Triển khai ở", "Cập nhật"],
                                         active, inactive, "Chưa có spec.")


def index_phases(config):
    folder = doc_path(config, "phases")
    out = [generated_line("index"), "# Phase", ""]
    phase_rows, details, issues, feedback = [], [], [], []
    for pdir in sorted(folder.glob("phase-*")):
        if not (pdir / "phase.md").exists():
            continue
        num = pdir.name.split("-")[1]
        code = f"PH-{num}"
        doc = read_md(pdir / "phase.md")
        status = doc["header"].get("Trạng thái", "")
        phase_rows.append([f"[{code}]({pdir.name}/phase.md)", name_of(doc["title"], code), status])
        rows = []
        for m in table_dicts(doc, "Mốc"):
            file = m.get("File", "")
            mpath = pdir / file
            mstatus = read_md(mpath)["header"].get("Trạng thái", "") if file and mpath.exists() else "Chưa làm"
            link = f"[{file}]({pdir.name}/{file})" if file and mpath.exists() else (file or "—")
            rows.append([m.get("Mốc", ""), m.get("Nội dung", ""), mstatus, link])
        details += ["", f"## {code} — {name_of(doc['title'], code)}", ""]
        details += md_table(["Mốc", "Nội dung", "Trạng thái", "File"], rows) if rows else ["Chưa có mốc."]
        has_summary = (pdir / "summary.md").exists()
        for src in sorted(pdir.glob("m[0-9]*.md")) + [pdir / "test.md"]:
            if not src.exists():
                continue
            where = f"{code}/M{src.name[1:].split('-')[0]}" if src.name.startswith("m") else f"{code} · test.md"
            for iss in table_dicts(read_md(src), "Vấn đề"):
                if not is_real(iss.get("Mã"), r"ISS-\d+-\d+"):
                    continue
                if iss.get("Trạng thái") not in CLOSED_ISS:
                    issues.append([iss["Mã"], f"[{where}]({pdir.name}/{src.name})", iss.get("Mô tả", ""), iss.get("Trạng thái", "")])
                if "Quy trình" in iss.get("Phân loại", "") and not has_summary:
                    feedback.append([f"{iss['Mã']} (chưa tổng hợp)", iss.get("Phân loại", ""), "—", iss.get("Mô tả", "")])
        if has_summary:
            for g in table_dicts(read_md(pdir / "summary.md"), "Góp ý cho quy trình"):
                if g.get("Loại", "").startswith("<"):
                    continue
                feedback.append([f"[{code}]({pdir.name}/summary.md)", g.get("Loại", ""),
                                 g.get("Luật / mẫu liên quan", ""), g.get("Đề xuất sửa", "")])
    out += md_table(["Phase", "Tên", "Trạng thái"], phase_rows) if phase_rows else ["Chưa có phase."]
    out += details
    out += ["", "## Vấn đề chưa đóng", ""]
    out += md_table(["Mã", "Ở", "Mô tả", "Trạng thái"], issues) if issues else ["Không có."]
    constraints = []
    dpath = doc_path(config, "decisions")
    if dpath.exists():
        for d in table_dicts(read_md(dpath), "") or decisions_rows(dpath):
            if is_real(d.get("Mã"), r"D-\d+") and d.get("Loại") in ("Phạm vi", "Quy trình") and d.get("Trạng thái") == "Hiệu lực":
                constraints.append([d["Mã"], d["Loại"], d.get("Quyết định", ""), d.get("Nguồn", "")])
    out += ["", "## Ràng buộc đang hiệu lực", ""]
    out += md_table(["Mã", "Loại", "Quyết định", "Nguồn"], constraints) if constraints else ["Không có."]
    out += ["", "## Góp ý cho quy trình", ""]
    out += md_table(["Nguồn", "Loại", "Luật / mẫu", "Đề xuất"], feedback) if feedback else ["Không có."]
    return folder / "README.md", "\n".join(out) + "\n"


def decisions_rows(path):
    """decisions.md không có mục ##: đọc bảng đầu tiên trong file."""
    rows = [cells(l) for l in path.read_text(encoding="utf-8").splitlines() if ROW.match(l)]
    if len(rows) < 2:
        return []
    return [dict(zip(rows[0], r)) for r in rows[2:]]


def build_index(config):
    specs = load_specs(config)
    return [index_requirements(config, specs), index_specs(config, specs), index_phases(config)]


def handwritten_indexes(config):
    """README có sẵn trong thư mục được đánh mục lục mà không phải file kit sinh."""
    mark = "<!-- Sinh bởi charter-kit"
    return [path for path, _ in build_index(config)
            if path.exists() and not path.read_text(encoding="utf-8").startswith(mark)]


def guard_indexes(config):
    found = handwritten_indexes(config)
    if found:
        names = ", ".join(str(p.relative_to(ROOT)) for p in found)
        fail(f"{names}: README viết tay, không phải mục lục do kit sinh. "
             "Chuyển nội dung sang tài liệu khác (hoặc xóa file) rồi chạy lại; kit không ghi đè [DC-11b]")


def cmd_index(args):
    config = load_config()
    guard_indexes(config)
    for path, text in build_index(config):
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
            say(f"  sinh {path.relative_to(ROOT)}")
        keep = path.parent / ".gitkeep"
        if keep.exists():
            keep.unlink()


# ---------- check ----------

SECRET = [
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "GitHub token"),
    (r"\bgithub_pat_[A-Za-z0-9_]{30,}", "GitHub token"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS access key"),
    (r"\bxox[abpr]-[A-Za-z0-9-]{10,}", "Slack token"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "API key"),
]


def git(*args, cwd=None):
    import subprocess
    r = subprocess.run(["git", *args], cwd=cwd or ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def tracked_files():
    code, out = git("ls-files", "-co", "--exclude-standard")
    if code != 0:
        return []
    return [f for f in out.splitlines()
            if not f.startswith((".charter/", "src/")) and (ROOT / f).exists()]


def template_for(config, rel):
    """Mẫu khuôn cứng tương ứng với một tài liệu dự án, hoặc None."""
    p = Path(rel)
    d = {c: config.get("docs", {}).get(c, MANIFEST["docs"][c]["default"]) for c in MANIFEST["docs"]}
    if p.name == "README.md":
        return None
    def inside(code):
        return rel.startswith(d[code])
    docs, tasks = MANIFEST["docs"], MANIFEST["task_templates"]
    if inside("requirements") and p.name.startswith("REQ-"):
        return docs["requirements"]["template"]
    if inside("specs") and p.name.startswith("SPEC-"):
        return docs["specs"]["template"]
    if inside("releases") and p.suffix == ".md":
        return docs["releases"]["template"]
    if inside("contracts") and p.suffix == ".md":
        return tasks["contract_errors"] if p.name == "errors.md" else docs["contracts"]["template"]
    if inside("repositories") and p.suffix == ".md":
        return docs["repositories"]["template"]
    if inside("phases") and p.parent.name.startswith("phase-"):
        if p.name in ("phase.md", "test.md", "summary.md"):
            return tasks[p.stem]
        if re.match(r"m\d+-", p.name):
            return tasks["milestone"]
        if p.name.startswith("cp-"):
            return tasks["checkpoint"]
    for code in ("glossary", "backlog", "decisions", "access"):
        if rel == d[code]:
            return MANIFEST["docs"][code]["template"]
    return None


def is_subsequence(items, reference):
    it = iter(reference)
    return all(any(x == r for r in it) for x in items)


def table_headers(path):
    """Hàng tiêu đề của mọi bảng trong file (hàng ngay trên dòng phân cách)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return [cells(lines[i]) for i in range(len(lines) - 1)
            if ROW.match(lines[i]) and ROW.match(lines[i + 1])
            and all(re.fullmatch(r":?-+:?", c) for c in cells(lines[i + 1]))
            and not (i > 0 and ROW.match(lines[i - 1]))]


def check_glossary(rel, template, errors):
    """Ba cột đầu cố định, sau đó được thêm cột; được chia mục ## theo nhóm (Q18)."""
    first = table_headers(KIT / "templates" / template)[0]
    tables = table_headers(ROOT / rel)
    if not tables:
        errors.append(f"{rel}: chưa có bảng thuật ngữ ({' | '.join(first)}) [DC-9a]")
    for cols in tables:
        if cols[:len(first)] != first:
            errors.append(f"{rel}: mỗi bảng thuật ngữ phải bắt đầu bằng các cột {' | '.join(first)}, đúng thứ tự [DC-9a]")
            break
    return read_md(ROOT / rel)


def check_structure(rel, template, errors):
    if template == MANIFEST["docs"]["glossary"]["template"]:
        return check_glossary(rel, template, errors)
    doc = read_md(ROOT / rel)
    tpl = read_md(KIT / "templates" / template)
    if list(doc["header"]) != list(tpl["header"]):
        errors.append(f"{rel}: bảng đầu phải có đúng các dòng {', '.join(tpl['header']) or '(không có)'} theo thứ tự [DC-9a]")
    if template == MANIFEST["docs"]["contracts"]["template"]:
        return doc
    sections = [s for s in doc["sections"] if not (template == MANIFEST["docs"]["requirements"]["template"] and s.startswith("Bổ sung "))]
    if not is_subsequence(sections, tpl["sections"]):
        errors.append(f"{rel}: mục phải nằm trong {' → '.join(tpl['sections'])}, đúng thứ tự, không thêm mục [DC-9a]")
    if "Lịch sử" in tpl["sections"] and "Lịch sử" not in doc["sections"]:
        errors.append(f"{rel}: thiếu mục Lịch sử [DC-4b]")
    if not tpl["sections"] and tpl["tables"] == {}:
        tcols = decisions_rows(KIT / "templates" / template)
        dcols = decisions_rows(ROOT / rel)
        if tcols and dcols and list(tcols[0]) != list(dcols[0]):
            errors.append(f"{rel}: cột bảng phải là {', '.join(tcols[0])} [DC-9a]")
    return doc


def check_history(rel, doc, errors):
    if "Cập nhật" not in doc["header"] or "Lịch sử" not in doc["sections"]:
        return
    rows = table_dicts(doc, "Lịch sử")
    if not rows:
        errors.append(f"{rel}: mục Lịch sử chưa có dòng nào [DC-4b]")
        return
    last = rows[-1]
    expected = f"{last.get('Ngày', '')} · {last.get('Nguồn', '')} — {last.get('Thay đổi', '')}"
    if doc["header"]["Cập nhật"] != expected:
        errors.append(f"{rel}: dòng Cập nhật phải ghi giống dòng cuối Lịch sử: `{expected}` [DC-4b]")


def project_owners(config):
    """[owners] trong charter.toml: đường dẫn ngoài tài liệu, cộng thêm vào [owners] của manifest."""
    return config.get("owners", {})


def owners_problems(config):
    problems = []
    docs = config.get("docs", {})
    access = docs.get("access", MANIFEST["docs"]["access"]["default"])
    access_local = str(Path(access).with_name(Path(access).stem + ".local.md"))
    for role, paths in project_owners(config).items():
        if role not in MANIFEST["owners"]:
            problems.append(f"[owners] trong charter.toml: vai trò `{role}` không có")
            continue
        if not isinstance(paths, list) or not all(isinstance(p, str) and p for p in paths):
            problems.append(f"[owners] trong charter.toml: `{role}` phải là danh sách đường dẫn")
            continue
        for p in paths:
            clean = p[2:] if p.startswith("./") else p
            if clean.startswith("/") or ".." in Path(clean).parts:
                problems.append(f"[owners] trong charter.toml: `{p}` phải là đường dẫn tương đối trong repo tài liệu")
            elif clean.startswith(".charter") or clean in ("charter.toml", access, access_local):
                problems.append(f"[owners] trong charter.toml: `{role}` không được khai báo `{p}` (.charter/, charter.toml, doc:access)")
            else:
                for code in MANIFEST["docs"]:
                    d = docs.get(code, MANIFEST["docs"][code]["default"])
                    if clean == d or (d.endswith("/") and clean.startswith(d)) or (clean.endswith("/") and d.startswith(clean)):
                        problems.append(f"[owners] trong charter.toml: `{p}` chồng lên doc:{code} (`{d}`); [owners] chỉ cho đường dẫn ngoài tài liệu")
                        break
    return problems


def check_owners_config(config, fail_now=False):
    problems = owners_problems(config)
    if problems and fail_now:
        fail("; ".join(problems))
    return problems


def owned(rel, role, config):
    d = {c: config.get("docs", {}).get(c, MANIFEST["docs"][c]["default"]) for c in MANIFEST["docs"]}
    import fnmatch
    if Path(rel).name == "README.md" and any(rel == d[c] + "README.md" for c in ("requirements", "specs", "phases")):
        return True
    if not owners_problems(config):
        for p in project_owners(config).get(role, []):
            p = p[2:] if p.startswith("./") else p
            if rel == p or (p.endswith("/") and rel.startswith(p)):
                return True
    for item in MANIFEST["owners"].get(role, []):
        code, _, pattern = item.partition(":")
        base = d[code]
        if not pattern:
            if rel == base or (base.endswith("/") and rel.startswith(base)):
                return True
        elif rel.startswith(base) and fnmatch.fnmatch(rel[len(base):], pattern):
            return True
    return False


def check_commits(config, since, errors, notes):
    if since:
        rng = [f"{since}..HEAD"]
    else:
        code, up = git("rev-parse", "--abbrev-ref", "@{upstream}")
        rng = [f"{up}..HEAD"] if code == 0 else ["HEAD", "--not", "--remotes"]
    code, out = git("log", "--format=%H%x09%s", *rng)
    if code != 0:
        notes.append("chưa có commit: bỏ qua kiểm commit")
        return
    for line in filter(None, out.splitlines()):
        sha, subject = line.split("\t", 1)
        m = re.search(r"\[([a-z-]+)\]:", subject)
        if not m or m.group(1) not in MANIFEST["owners"]:
            notes.append(f"! commit {sha[:7]}: commit không có vai trò; nếu do agent tạo thì sai [GP-4a]")
            continue
        _, files = git("diff-tree", "--no-commit-id", "--name-only", "-r", sha)
        for f in files.splitlines():
            if f.startswith(".charter"):
                errors.append(f"commit {sha[:7]}: chạm `.charter/` [AS-5a]")
            elif not owned(f, m.group(1), config):
                errors.append(f"commit {sha[:7]} [{m.group(1)}]: đổi `{f}` ngoài quyền vai trò [GP-4b], [WF-10a]")


def cmd_check(args):
    since = args[args.index("--since") + 1] if "--since" in args else None
    config = load_config()
    errors, notes = [], []

    # .charter/ sạch và khớp tag
    kit_dir = ROOT / ".charter"
    if config.get("kit_version") != VERSION:
        errors.append(f"charter.toml ghi kit_version {config.get('kit_version')}, kit đang là {VERSION}")
    code, dirty = git("status", "--porcelain", cwd=kit_dir)
    if code != 0:
        errors.append(".charter/ không phải repo git (submodule)")
    else:
        if dirty:
            errors.append(".charter/ có thay đổi: không sửa kit trong dự án [AS-5a]")
        code, tag = git("describe", "--tags", "--exact-match", "HEAD", cwd=kit_dir)
        if code != 0 or tag != f"v{VERSION}":
            errors.append(f".charter/ phải ở đúng tag v{VERSION} (đang: {tag or 'không có tag'})")

    # đủ tài liệu bắt buộc
    for c, doc in MANIFEST["docs"].items():
        if doc["required"] and not doc_path(config, c).exists():
            errors.append(f"thiếu tài liệu bắt buộc doc:{c} ({doc_path(config, c).relative_to(ROOT)})")
    for repo in config.get("repos", []):
        rp = doc_path(config, "repositories") / f"{repo['name']}.md"
        if not rp.exists():
            errors.append(f"thiếu {rp.relative_to(ROOT)} cho repo {repo['name']} [RP-2a]")

    errors += check_owners_config(config)

    files = tracked_files()
    known = {c for v in MANIFEST["rules"].values() for c in v["codes"]}
    aliases = MANIFEST.get("aliases", {})
    for rel in files:
        if not rel.endswith(".md"):
            continue
        text = (ROOT / rel).read_text(encoding="utf-8")
        tpl = template_for(config, rel)
        if tpl:
            doc = check_structure(rel, tpl, errors)
            check_history(rel, doc, errors)
        # link không hỏng
        for target in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"`[^`]*`", "", text)):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            if not (ROOT / rel).parent.joinpath(unquote(target.split("#")[0])).exists():
                errors.append(f"{rel}: link hỏng `{target}`")
        # mã cũ còn sót
        for c in set(re.findall(r"\[([A-Z]{2}-\d+[a-z])\]", text)):
            if c not in known:
                hint = f"; đổi thành [{aliases[c]}]" if c in aliases else ""
                errors.append(f"{rel}: mã luật [{c}] không tồn tại hoặc đã bỏ ở kit v{VERSION}{hint}")

    # secret trong file có commit
    for rel in files:
        path = ROOT / rel
        if not path.is_file() or path.stat().st_size > 1_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern, label in SECRET:
            if re.search(pattern, text):
                errors.append(f"{rel}: có vẻ chứa {label} [AS-2a]")

    # gitignore
    must_ignore = ["x.local.md", "src/x"]
    lock = read_lock()
    for agent in lock["agents"]:
        adapter = tomllib.loads((KIT / "adapters" / agent / "adapter.toml").read_text(encoding="utf-8"))
        must_ignore += [f["target"] for f in adapter["files"] if f.get("gitignore")]
    for p in must_ignore:
        if git("check-ignore", "-q", "--no-index", p)[0] != 0:
            errors.append(f".gitignore chưa loại `{p.replace('x.local.md', '*.local.md').replace('src/x', 'src/')}`")

    # file sinh không bị sửa tay
    for rel, entry in lock["files"].items():
        path = ROOT / rel
        if not path.exists():
            errors.append(f"thiếu file sinh {rel}: chạy lại lệnh sinh")
        elif sha256(path.read_bytes()) != entry["hash"]:
            errors.append(f"{rel} bị sửa tay (hash lệch charter.lock) [DC-11a]")

    # mục lục đã cập nhật
    handwritten = handwritten_indexes(config)
    for path in handwritten:
        errors.append(f"{path.relative_to(ROOT)}: README viết tay ở chỗ mục lục sinh; chuyển nội dung đi rồi chạy `charter index` [DC-11b]")
    for path, text in build_index(config):
        if path in handwritten:
            continue
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            errors.append(f"mục lục {path.relative_to(ROOT)} chưa cập nhật: chạy `charter index` [DC-11b]")

    check_commits(config, since, errors, notes)

    for n in notes:
        say(f"  · {n}")
    if errors:
        for e in errors:
            say(f"  ✗ {e}")
        say(f"check: {len(errors)} lỗi")
        sys.exit(1)
    say("check: sạch")


COMMANDS = {"init": cmd_init, "agent": cmd_agent, "check": cmd_check, "index": cmd_index}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        fail("cách dùng: charter <" + "|".join(COMMANDS) + "> …")
    COMMANDS[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
