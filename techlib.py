"""Read-only catalog queries; sync regenerates Markdown from validated JSON."""
import argparse
from datetime import date
import json
import os
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
ID_PATTERN = re.compile(r"[A-Z]+-\d+")
TEXT_FIELDS = (
    "id", "name", "summary", "notes", "category", "verification",
    "license_status", "path",
)
CATEGORIES = {
    "UI": "介面與互動設計", "ENG": "工程與桌面應用", "GAME": "遊戲框架與引擎",
    "RENDER": "圖形渲染", "ART": "美術與素材製作", "ANIM": "角色與動畫",
    "FX": "特效與操作回饋", "AI": "模型與開發代理", "AUTO": "自動化與測試",
    "OPS": "版本管理與發布", "SCENE": "視差與場景光照",
}


def safe_path(entry):
    """Allow only the canonical, non-symlink knowledge card for an ID."""
    entry_id = entry.get("id")
    if not isinstance(entry_id, str) or not ID_PATTERN.fullmatch(entry_id):
        raise ValueError("Invalid entry ID")
    relative = "knowledge/" + entry_id + ".md"
    if entry.get("path") != relative:
        raise ValueError(f"Invalid path for {entry_id}: expected {relative}")
    base = ROOT.resolve()
    directory = base / "knowledge"
    target = base / relative
    if directory.resolve() != directory or target.is_symlink():
        raise ValueError(f"Symlinked generated path is not allowed: {relative}")
    if target.resolve().parent != directory:
        raise ValueError(f"Generated path escapes knowledge/: {relative}")
    return target


def validate_data(data):
    """Validate the entire source before any generated file is changed."""
    if not isinstance(data, dict):
        raise ValueError("Catalog must be an object")
    for field in ("version", "updated"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"Missing or invalid catalog field: {field}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data["updated"]):
        raise ValueError("updated must be a valid ISO date (YYYY-MM-DD)")
    try:
        date.fromisoformat(data["updated"])
    except ValueError as exc:
        raise ValueError("updated must be a valid ISO date (YYYY-MM-DD)") from exc
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("entries must be a non-empty array")
    seen = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ValueError(f"Entry {index} must be an object")
        for field in TEXT_FIELDS:
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                raise ValueError(f"Entry {index}: missing or invalid {field}")
        entry_id = entry["id"]
        if entry_id in seen:
            raise ValueError(f"Duplicate entry ID: {entry_id}")
        seen.add(entry_id)
        if entry["category"] != entry_id.split("-", 1)[0]:
            raise ValueError(f"Category does not match ID: {entry_id}")
        sources = entry.get("sources")
        if not isinstance(sources, list) or any(
            not isinstance(source, str) or not source.strip() for source in sources
        ):
            raise ValueError(f"Invalid sources array: {entry_id}")
        if "source_titles" in entry:
            titles = entry["source_titles"]
            if (not isinstance(titles, list) or len(titles) != len(sources)
                    or any(not isinstance(title, str) or not title.strip() for title in titles)):
                raise ValueError(f"Expected one title per source: {entry_id}")
        safe_path(entry)
    return entries


def load():
    data = json.loads((ROOT / "technology-index.json").read_text(encoding="utf-8"))
    validate_data(data)
    return data


def search(entries, query):
    terms = query.casefold().split()
    scored = []
    for entry in entries:
        title = (entry["id"] + " " + entry["name"] + " " + entry["summary"]).casefold()
        body = json.dumps(entry, ensure_ascii=False).casefold()
        score = sum(3 * (term in title) + (term in body) for term in terms)
        if score:
            scored.append((score, entry))
    return [entry for _, entry in sorted(scored, key=lambda pair: (-pair[0], pair[1]["id"]))]


def card(entry, level=1):
    heading = "#" * level
    titles = entry.get("source_titles")
    links = "\n".join(
        f"- [{titles[i]}]({url})" if titles else f"- <{url}>"
        for i, url in enumerate(entry["sources"])
    ) or "尚待補充來源。"
    return (
        f"{heading} {entry['id']}｜{entry['name']}\n\n{entry['summary']}\n\n"
        f"{entry['notes']}\n\n{heading}# 查核範圍與授權\n\n"
        f"{entry['verification']}\n\n{entry['license_status']}\n\n"
        f"{heading}# 參考資料\n\n{links}\n"
    )


def catalog(entries):
    groups = {}
    for entry in entries:
        groups.setdefault(entry["category"], []).append(entry)
    sections = [
        "# 技術目錄",
        f"共 {len(groups)} 類、{len(entries)} 組。點選技術名稱，查看適用情境、限制與來源。",
    ]
    for category, group in groups.items():
        sections.append(f"## {CATEGORIES.get(category, category)}（{category}）")
        sections.append("\n".join(
            f"- [{item['id']} · {item['name']}]({item['path']})　{item['summary']}"
            for item in group
        ))
    return "\n\n".join(sections) + "\n"


def generated_outputs(data):
    entries = validate_data(data)
    expected_ids = {entry["id"] for entry in entries}
    for path in (ROOT / "knowledge").glob("*.md"):
        if ID_PATTERN.fullmatch(path.stem) and path.stem not in expected_ids:
            raise ValueError(f"Unindexed generated card: knowledge/{path.name}")
    outputs = {safe_path(entry): card(entry) for entry in entries}
    outputs[ROOT / "CATALOG.md"] = catalog(entries)
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8").strip()
    architecture = (ROOT / "architectures" / "README.md").read_text(encoding="utf-8").strip()
    outputs[ROOT / "AI_CONTEXT.md"] = (
        "# Teafox Technology Library — AI Context\n\n"
        f"- 版本：{data['version']}\n- 更新日期：{data['updated']}\n"
        f"- 技術條目：{len(entries)} 組\n"
        "- 本檔包含選型原則、架構範例與完整卡片。請依需求選讀，引用條目 ID 與來源。\n"
        "- 本檔由 technology-index.json、AGENTS.md 與 architectures/README.md 生成。"
        "離線副本需另行更新。\n\n"
        + re.sub(r"^#(?=#* )", "##", agents, flags=re.MULTILINE)
        + "\n\n" + re.sub(r"^#(?=#* )", "##", architecture, flags=re.MULTILINE)
        + "\n\n## 技術卡片\n\n"
        + "\n\n".join(card(entry, level=3).rstrip() for entry in entries) + "\n"
    )
    for path in outputs:
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f"Symlinked generated path is not allowed: {path.name}")
        if path.exists() and not path.is_file():
            raise ValueError(f"Generated path is not a file: {path.name}")
    return outputs


def sync(data):
    # Validate and render everything before writing. Stage every output first.
    # Replacement is atomic per file; a process/disk failure can still interrupt
    # the multi-file update. A later validate detects any such inconsistency.
    outputs = generated_outputs(data)
    staged = []
    try:
        for path, content in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", newline="\n", dir=path.parent,
                prefix=".techlib-", suffix=".tmp", delete=False,
            ) as handle:
                temporary = Path(handle.name)
                staged.append((temporary, path))
                handle.write(content)
                handle.flush()
                os.fsync(handle.fileno())
            os.chmod(temporary, path.stat().st_mode & 0o777 if path.exists() else 0o644)
        for temporary, path in staged:
            os.replace(temporary, path)
    finally:
        for temporary, _ in staged:
            if temporary.exists():
                temporary.unlink()


def validate_generated(data):
    mismatches = []
    for path, expected in generated_outputs(data).items():
        if not path.is_file() or path.read_text(encoding="utf-8") != expected:
            mismatches.append(path.relative_to(ROOT).as_posix())
    if mismatches:
        raise ValueError("Generated files are missing or stale: " + ", ".join(mismatches))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["list", "search", "show", "compare", "validate", "sync"])
    parser.add_argument("query", nargs="*")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        data = load()
        entries = data["entries"]
        by_id = {entry["id"]: entry for entry in entries}
        if args.command == "sync":
            sync(data)
            print("Synced")
            return 0
        if args.command == "validate":
            validate_generated(data)
            print(f"Validated {len(entries)} entries")
            return 0
        if args.command == "search":
            if not args.query or not " ".join(args.query).strip():
                parser.error("search requires a query")
            result = search(entries, " ".join(args.query))
        elif args.command in ("show", "compare"):
            if not args.query or any(item.upper() not in by_id for item in args.query):
                parser.error("provide valid entry IDs")
            result = [by_id[item.upper()] for item in args.query]
        else:
            result = entries
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif args.command in ("show", "compare"):
            print("\n".join(card(entry) for entry in result))
        else:
            print("\n".join(
                f"{entry['id']} | {entry['name']} | {entry['summary']}" for entry in result
            ) or "No matches")
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
