"""Sample up to ten new or revised Markdown rules across one editing task."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import random
import re
import secrets
from tempfile import NamedTemporaryFile
from typing import NamedTuple

LIMIT = 10


class Rule(NamedTuple):
    path: str
    line: int
    section: str
    text: str

    def fingerprint(self) -> str:
        return sha256((self.section + "\n" + self.text).encode()).hexdigest()


def rules(path: Path) -> list[Rule]:
    """Treat a list item or prose paragraph as one rule, including wrapped lines."""
    if not path.exists():
        return []
    results: list[Rule] = []
    section, fence, text = "", "", ""
    start = 0
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    for number, raw in enumerate([*lines, ""], 1):
        line = raw.strip()
        if fence:
            if line.startswith(fence) and not line.strip(fence[0]):
                fence = ""
            continue
        item = re.match(r"^(?:[-+*]|\d+[.)])\s+", line)
        heading = re.match(r"^#{1,6}\s+(.*)", line)
        code = re.match(r"^(~{3,}|`{3,})", line)
        if not line or item or heading or code or line == "---":
            if text:
                results.append(Rule(str(path), start, section, text))
                text = ""
            if code:
                fence = code[0]
            elif number == 1 and line == "---":
                fence = "---"
            elif heading:
                section = heading[1]
            if not item:
                continue
            line = line[item.end():]
        if not text:
            start = number
        text = f"{text} {line}".strip()
    return results


def snapshot(paths: list[Path]) -> Path:
    files = {
        str(path): [rule.fingerprint() for rule in rules(path)]
        for path in dict.fromkeys(p.expanduser().resolve() for p in paths)
    }
    # Store fingerprints, not document contents. Keep the draw stable on retries.
    with NamedTemporaryFile("w", prefix="rule-review-", suffix=".json", delete=False) as f:
        json.dump({"files": files, "seed": secrets.token_hex(16)}, f)
        return Path(f.name)


def sample(baseline: Path) -> tuple[int, list[Rule]]:
    data = json.loads(baseline.read_text())
    changed: list[Rule] = []
    for path, fingerprints in data["files"].items():
        old = Counter(fingerprints)
        for rule in rules(Path(path)):
            key = rule.fingerprint()
            if old[key]:
                old[key] -= 1
            else:
                changed.append(rule)
    count = len(changed)
    if count > LIMIT:
        changed = sorted(random.Random(data["seed"]).sample(changed, LIMIT))
    return count, changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    commands.add_parser("before").add_argument("files", type=Path, nargs="+")
    commands.add_parser("after").add_argument("snapshot", type=Path)
    args = parser.parse_args()
    if args.mode == "before":
        print(snapshot(args.files))
    else:
        count, selected = sample(args.snapshot)
        print(json.dumps({"changed": count, "rules": [r._asdict() for r in selected]},
                         ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
