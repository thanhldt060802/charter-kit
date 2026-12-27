"""CLI charter-kit (DESIGN mục 12). Chỉ dùng thư viện chuẩn Python >= 3.11."""

import hashlib
import json
import re
import shutil
import sys
import tomllib
from pathlib import Path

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
    # TODO(4c): chạy `charter index` để sinh mục lục.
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


COMMANDS = {"init": cmd_init, "agent": cmd_agent}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        fail("cách dùng: charter <" + "|".join(COMMANDS) + "> …")
    COMMANDS[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
