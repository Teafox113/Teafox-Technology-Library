"""Regression tests for export integrity and safe failed synchronization."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "techlib.py"


class TechlibTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        shutil.copyfile(SOURCE, self.root / "techlib.py")
        (self.root / "AGENTS.md").write_text("# Rules\nRead sources.\n", encoding="utf-8")
        (self.root / "architectures").mkdir()
        (self.root / "architectures" / "README.md").write_text(
            "# 架構\n使用最小方案。\n", encoding="utf-8"
        )
        self.data = {
            "version": "1.1.1", "updated": "2026-12-13",
            "entries": [self.entry("GAME-01", "PixiJS", "2D 渲染"),
                        self.entry("SCENE-02", "Light Switch", "光照與視差")],
        }
        self.write_data()

    @staticmethod
    def entry(entry_id, name, summary):
        return {
            "id": entry_id, "name": name, "summary": summary,
            "notes": "用途與限制。", "category": entry_id.split("-")[0],
            "sources": ["https://example.com/"],
            "verification": "未實測", "license_status": "待查核",
            "path": f"knowledge/{entry_id}.md",
        }

    def write_data(self):
        (self.root / "technology-index.json").write_text(
            json.dumps(self.data, ensure_ascii=False), encoding="utf-8"
        )

    def cli(self, *arguments, optimized=False):
        command = [sys.executable]
        if optimized:
            command.append("-O")
        command.extend([str(self.root / "techlib.py"), *arguments])
        return subprocess.run(command, capture_output=True, text=True, encoding="utf-8")

    def require_success(self, *arguments):
        result = self.cli(*arguments)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def snapshot(self):
        return {
            path.relative_to(self.root).as_posix(): path.read_bytes()
            for path in self.root.rglob("*.md")
        }

    def test_sync_is_repeatable_and_context_is_self_contained(self):
        self.require_success("sync")
        self.require_success("validate")
        context = (self.root / "AI_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("1.1.1", context)
        self.assertIn("2026-12-13", context)
        self.assertIn("使用最小方案。", context)
        self.assertIn("Read sources.", context)
        before = self.snapshot()
        self.require_success("sync")
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(list(self.root.rglob(".techlib-*.tmp")), [])

    def test_validate_rejects_extra_export_content_even_under_optimization(self):
        self.require_success("sync")
        for relative in ("CATALOG.md", "AI_CONTEXT.md", "knowledge/GAME-01.md"):
            with self.subTest(file=relative):
                path = self.root / relative
                before = path.read_bytes()
                path.write_bytes(before + b"\nUNEXPECTED CONTENT\n")
                result = self.cli("validate", optimized=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(relative, result.stderr)
                path.write_bytes(before)

    def test_source_changes_reach_cards_and_portable_context(self):
        self.require_success("sync")
        self.data["entries"][0]["sources"] = ["https://example.com/new-reference"]
        self.data["entries"][0]["source_titles"] = ["技術文件"]
        self.write_data()
        stale = self.cli("validate", optimized=True)
        self.assertNotEqual(stale.returncode, 0)
        for name in ("knowledge/GAME-01.md", "AI_CONTEXT.md"):
            self.assertIn(name, stale.stderr)
        self.require_success("sync")
        self.require_success("validate")
        for name in ("knowledge/GAME-01.md", "AI_CONTEXT.md"):
            content = (self.root / name).read_text(encoding="utf-8")
            self.assertEqual(content.count("https://example.com/new-reference"), 1)
            self.assertIn("[技術文件](https://example.com/new-reference)", content)
            self.assertEqual(content.count("\n# "), 0)
        context = (self.root / "AI_CONTEXT.md").read_text(encoding="utf-8")
        self.assertIn("<https://example.com/>", context)
        self.data["entries"][0]["source_titles"] = []
        self.write_data()
        self.assertNotEqual(self.cli("sync").returncode, 0)

    def test_invalid_tail_entry_does_not_partially_update_earlier_cards(self):
        self.require_success("sync")
        before = self.snapshot()
        original = copy.deepcopy(self.data)
        for defect in ("duplicate", "path", "missing", "sources", "category"):
            with self.subTest(defect=defect):
                self.data = copy.deepcopy(original)
                self.data["entries"][0]["notes"] = "MUST NOT BE WRITTEN"
                last = self.data["entries"][-1]
                if defect == "duplicate":
                    self.data["entries"].append(copy.deepcopy(self.data["entries"][0]))
                elif defect == "path":
                    last["path"] = "../escape.md"
                elif defect == "missing":
                    del last["name"]
                elif defect == "sources":
                    last["sources"] = "not-an-array"
                else:
                    last["category"] = "WRONG"
                self.write_data()
                result = self.cli("sync", optimized=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.snapshot(), before)
                self.assertFalse((self.root.parent / "escape.md").exists())

    def test_unindexed_generated_card_is_reported_without_deletion(self):
        self.require_success("sync")
        orphan = self.root / "knowledge" / "GAME-99.md"
        orphan.write_text("Keep for review", encoding="utf-8")
        for command in ("validate", "sync"):
            with self.subTest(command=command):
                result = self.cli(command)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Unindexed", result.stderr)
                self.assertEqual(orphan.read_text(encoding="utf-8"), "Keep for review")

    def test_missing_architecture_prevents_partial_sync(self):
        self.require_success("sync")
        (self.root / "architectures" / "README.md").unlink()
        before = self.snapshot()
        self.data["entries"][0]["notes"] = "MUST NOT BE WRITTEN"
        self.write_data()
        self.assertNotEqual(self.cli("sync").returncode, 0)
        self.assertEqual(self.snapshot(), before)

    def test_symlinked_knowledge_directory_cannot_write_outside_root(self):
        with tempfile.TemporaryDirectory() as outside:
            try:
                (self.root / "knowledge").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Symlink creation is unavailable")
            result = self.cli("sync")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(list(Path(outside).iterdir()), [])

    def test_queries_remain_machine_readable_and_invalid_ids_fail(self):
        result = self.require_success("search", "光照", "--json")
        self.assertEqual([item["id"] for item in json.loads(result.stdout)], ["SCENE-02"])
        result = self.require_success("compare", "GAME-01", "SCENE-02", "--json")
        self.assertEqual(len(json.loads(result.stdout)), 2)
        self.assertNotEqual(self.cli("show", "MISSING-99").returncode, 0)
        self.assertNotEqual(self.cli("search", " ").returncode, 0)


if __name__ == "__main__":
    unittest.main()
