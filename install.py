#!/usr/bin/env python3
"""Install Codex Model Router without changing global model/configuration settings."""
from pathlib import Path
import argparse
import sys
import shutil

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--project", type=Path, help="Existing project directory for project-scoped skill and agents")
    group.add_argument("--user", action="store_true", help="Install for the current user")
    parser.add_argument("--dry-run", action="store_true", help="Print intended changes without writing")
    args = parser.parse_args()
    home = Path.home() if args.user else args.project.expanduser().resolve()
    if not home.is_dir():
        parser.error("The project directory must already exist.")
    skill_dir = home / ".agents" / "skills" / "codex-model-router"
    agent_dir = home / ".codex" / "agents"
    sources = [(ROOT / "skills/codex-model-router/SKILL.md", skill_dir / "SKILL.md")]
    sources += [(p, agent_dir / p.name) for p in sorted((ROOT / "agents").glob("router_*.toml"))]
    if len(sources) != 9 or not all(src.is_file() for src, _ in sources):
        parser.error("Incomplete source package; expected a skill and eight custom agents.")
    conflicts = []
    for src, dst in sources:
        # Do not follow a symlink at or below the selected installation root.
        candidates = [dst] + [p for p in dst.parents if p != home and home in p.parents]
        if any(p.is_symlink() for p in candidates):
            conflicts.append(f"{dst}: symlink in destination path")
        elif dst.exists() and (not dst.is_file() or dst.read_bytes() != src.read_bytes()):
            conflicts.append(f"{dst}: existing different file")
    if conflicts:
        print("No changes written. Resolve these conflicts first:", file=sys.stderr)
        print("\n".join(conflicts), file=sys.stderr)
        return 1
    for src, dst in sources:
        if dst.is_file() and dst.read_bytes() == src.read_bytes():
            print(f"Unchanged: {dst}")
        else:
            print(f"{'Would install' if args.dry_run else 'Install'}: {dst}")
            if not args.dry_run:
                dst.parent.mkdir(parents=True, exist_ok=True)
                # Exclusive creation prevents replacing a file created after preflight.
                with src.open("rb") as inp, dst.open("xb") as out:
                    shutil.copyfileobj(inp, out)
    return 0

if __name__ == "__main__":
    sys.exit(main())
