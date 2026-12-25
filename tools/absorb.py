#!/usr/bin/env python3
"""Chuyển bản dịch bị ghi thẳng vào main_menu/ sang translation/, rồi build lại."""
import collections
import re
import subprocess
import sys

sys.dont_write_bytecode = True
import build as b

LOOSE = re.compile(r'^\s*"?([^\s:#"][^:\s"]*)"?:\d*\s*"(.*)"\s*(?:#[^"]*)?$')


def main():
    sources = collections.defaultdict(list)
    for path in b.SRC.rglob("*.yml"):
        sources[path.name].append(path)
    plan, problems = [], []
    for rel in b.hand_edited():
        path = b.OUT / rel
        found = {m[1]: m[2] for line in path.read_text("utf-8-sig").splitlines() if (m := LOOSE.match(line))}
        if (b.SRC / rel).exists():
            source = b.SRC / rel
        elif sources[path.name]:
            source = max(sources[path.name], key=lambda p: len(b.entries(p).keys() & found.keys()))
        else:
            problems.append(f"{rel}: không có file nguồn")
            continue
        english = b.entries(source)
        unknown = [k for k in found if k not in english and not b.EXTRA_OK.search(k)]
        problems += [f"{rel}: key không có trong nguồn: {k}" for k in unknown]
        plan.append((source.relative_to(b.SRC), {k: v for k, v in found.items() if v != english.get(k)}))
    if problems:
        print("DỪNG, chưa thay đổi gì:\n" + "\n".join("  " + p for p in problems))
        return 2
    for rel, values in plan:
        target = b.TRA / rel
        merged = b.entries(target) if target.exists() else {}
        merged.update(values)
        if merged:
            target.parent.mkdir(parents=True, exist_ok=True)
            body = "".join(f' {k}: "{v}"\n' for k, v in merged.items())
            target.write_bytes(b.BOM + ("l_english:\n" + body).encode())
        print(f"{rel.as_posix()}: nhận {len(values)} chuỗi")
    return subprocess.run([sys.executable, str(b.ROOT / "tools" / "build.py"), "--force"]).returncode


if __name__ == "__main__":
    sys.exit(main())
