import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PackageTests(unittest.TestCase):
    def test_native_agent_presets(self):
        files = list((ROOT / "agents").glob("router_*.toml"))
        self.assertEqual(len(files), 8)
        pairs = set()
        for path in files:
            with path.open("rb") as f:
                agent = tomllib.load(f)
            self.assertEqual(agent["name"], path.stem)
            self.assertTrue(agent["description"])
            self.assertTrue(agent["developer_instructions"])
            pairs.add((agent["model"], agent["model_reasoning_effort"]))
        self.assertEqual(pairs, {(m, e) for m in ("gpt-6.2-sol", "gpt-6.2-astra") for e in ("low", "medium", "high", "xhigh")})

    def run_install(self, project, *args):
        return subprocess.run([sys.executable, str(ROOT / "install.py"), "--project", str(project), *args], capture_output=True, text=True)

    def test_install_dry_run_idempotence_and_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            self.assertEqual(self.run_install(project, "--dry-run").returncode, 0)
            self.assertFalse((project / ".codex").exists())
            self.assertEqual(self.run_install(project).returncode, 0)
            installed = list((project / ".codex/agents").glob("*.toml"))
            self.assertEqual(len(installed), 8)
            skill = project / ".agents/skills/codex-model-router/SKILL.md"
            self.assertEqual(skill.read_bytes(), (ROOT / "skills/codex-model-router/SKILL.md").read_bytes())
            for dest in installed:
                self.assertEqual(dest.read_bytes(), (ROOT / "agents" / dest.name).read_bytes())
            self.assertEqual(self.run_install(project).returncode, 0)
            installed[0].write_text("user edit")
            self.assertNotEqual(self.run_install(project).returncode, 0)
            self.assertEqual(installed[0].read_text(), "user edit")

    def test_preflight_collision_leaves_other_files_untouched(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            p = project / ".codex/agents/router_developer.toml"
            p.parent.mkdir(parents=True)
            p.write_text("existing")
            self.assertNotEqual(self.run_install(project).returncode, 0)
            self.assertFalse((project / ".agents").exists())
            self.assertEqual(list(p.parent.glob("*.toml")), [p])

    def test_symlink_conflict(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as outside:
            project = Path(tmp)
            (project / ".codex").symlink_to(outside, target_is_directory=True)
            self.assertNotEqual(self.run_install(project).returncode, 0)
            self.assertEqual(list(Path(outside).iterdir()), [])

if __name__ == "__main__":
    unittest.main()
