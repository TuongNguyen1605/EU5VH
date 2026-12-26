#!/usr/bin/env python3
"""Sinh main_menu/localization/english/ từ source/ (English gốc) và translation/ (chỉ key đã dịch).

  python3 tools/build.py                 kiểm tra và sinh lại mod
  python3 tools/build.py --update-lock   chốt bản English hiện tại làm mốc cho mọi key đã dịch
  python3 tools/build.py --force         cho phép bỏ file trong main_menu/ không do script sinh ra

Chuỗi lỗi cú pháp được giữ tiếng Anh và script trả mã thoát 1.
"""
import collections
import hashlib
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, TRA = ROOT / "source", ROOT / "translation"
OUT = ROOT / "main_menu" / "localization" / "english"
LOCK = ROOT / "tools" / "source.lock.json"
MANIFEST = ROOT / "tools" / "output.manifest.json"
GLOSSARY = ROOT / "glossary" / "glossary.tsv"
BOM = b"\xef\xbb\xbf"
ENTRY = re.compile(r'^(\s*)([^\s:#][^:\s]*):(\d*)(\s*)"(.*)"(\s*(?:#[^"]*)?)$')
TOKEN = re.compile(r'\[[^\]]*\]|\$[^$\s]*\$|#!|#(?=[A-Za-z])[^\s!#\[\]$"]+|@\w+!|\\n')
QUOTED = re.compile(r"'[^']*'")
# Đại từ tiếng Anh: tiếng Việt được phép lược bớt hoặc lặp lại.
PRONOUN = re.compile(r"\[[^\]]*\.Get(?:HerHis|HisHer|HeShe|SheHe|HimHer|HerHim|HersHis|HisHers|HerselfHimself|HimselfHerself)\w*[^\]]*\]")
# Key chỉ tồn tại trong bản dịch, được chép thêm vào cuối file.
EXTRA_OK = re.compile(r"vietnamese_language$")


def lines(path):
    return path.read_bytes().decode("utf-8-sig").splitlines(keepends=True)


def entries(path):
    found = {}
    for number, line in enumerate(lines(path), 1):
        body = line.rstrip("\r\n")
        match = ENTRY.match(body)
        if match:
            found[match[2]] = match[5]
        elif body.strip() and not body.strip().startswith("#") and not re.match(r"\s*l_english:\s*(#.*)?$", body):
            sys.exit(f"Dòng không đọc được: {path.relative_to(ROOT)}:{number}")
    return found


def digest(text):
    return hashlib.sha1(text.encode()).hexdigest()[:10]


def fingerprint(data):
    return hashlib.sha1(data.replace(b"\r\n", b"\n")).hexdigest()


def hand_edited():
    """File trong đầu ra bị sửa hoặc thêm bằng tay, sẽ mất nếu build."""
    known = json.loads(MANIFEST.read_text("utf-8")) if MANIFEST.exists() else {}
    return [
        rel
        for path in sorted(OUT.rglob("*.yml"))
        if known.get(rel := path.relative_to(OUT).as_posix()) != fingerprint(path.read_bytes())
    ]


def term_pattern(english):
    return re.compile(rf"(?<![A-Za-z]){re.escape(english)}(?:s|es)?(?![A-Za-z])", re.I)


def load_terms():
    """Mọi cặp (mẫu tiếng Anh, từ chuẩn) trong glossary."""
    if not GLOSSARY.exists():
        return []
    rows = (row.split("\t") for row in GLOSSARY.read_text("utf-8").splitlines()[1:])
    return [(term_pattern(row[0]), row[1]) for row in rows if len(row) > 1]


def load_glossary():
    """Các cặp (mẫu tiếng Anh, từ chuẩn, từ cần tránh) để cảnh báo lệch thuật ngữ."""
    if not GLOSSARY.exists():
        return []
    rules = []
    for row in GLOSSARY.read_text("utf-8").splitlines()[1:]:
        english, vietnamese, avoid = (row.split("\t") + ["", ""])[:3]
        pattern = term_pattern(english)
        rules += [(pattern, vietnamese, word) for word in avoid.split(",") if word]
    return rules


def compare(english, vietnamese):
    """Trả về 'ok', 'warn' (khác chữ trong nháy đơn bên trong [...] hoặc khác số đại từ) hoặc 'error'."""
    a, b = (collections.Counter(TOKEN.findall(s)) for s in (english, vietnamese))
    if a == b:
        return "ok"
    norm = lambda c: collections.Counter(QUOTED.sub("''", t) for t in c.elements())
    strip = lambda c: collections.Counter(t for t in norm(c).elements() if not PRONOUN.fullmatch(t))
    return "warn" if strip(a) == strip(b) else "error"


def main():
    update = "--update-lock" in sys.argv
    if "--force" not in sys.argv and (edited := hand_edited()):
        print("DỪNG: các file sau được sửa hoặc thêm thẳng vào main_menu/. Hãy chuyển nội dung vào translation/:")
        print("\n".join("  " + rel for rel in edited))
        return 2
    lock = json.loads(LOCK.read_text("utf-8")) if LOCK.exists() else {}
    new_lock, report, outputs = {}, collections.defaultdict(list), {}
    total = done = 0
    glossary = load_glossary()
    terms = load_terms()
    for src in sorted(SRC.rglob("*.yml")):
        total += len(entries(src))
    for tra in sorted(TRA.rglob("*.yml")):
        rel = tra.relative_to(TRA).as_posix()
        src = SRC / rel
        if not src.exists():
            report["error"].append(f"{rel}: không có file nguồn")
            continue
        english, vietnamese = entries(src), entries(tra)
        result, used = [], set()
        for line in lines(src):
            body = line.rstrip("\r\n")
            end = line[len(body):]
            match = ENTRY.match(body)
            if match and match[2] in vietnamese:
                key, value = match[2], vietnamese[match[2]]
                used.add(key)
                status = compare(match[5], value)
                if status != "ok":
                    report[status].append(f"{rel}: {key}")
                for pattern, term, avoid in glossary:
                    # Bỏ qua nếu từ đó là chuẩn của một khái niệm khác cũng có trong câu (Vassal = chư hầu).
                    owned = any(t.lower() == avoid and p.search(match[5]) for p, t in terms)
                    if not owned and avoid in value.lower() and pattern.search(match[5]):
                        report["term"].append(f"{rel}: {key} dùng '{avoid}', chuẩn là '{term}'")
                old = lock.get(rel, {}).get(key)
                current = digest(match[5])
                if old and old != current and not update:
                    report["stale"].append(f"{rel}: {key}")
                new_lock.setdefault(rel, {})[key] = current if update or not old else old
                if status != "error":
                    done += 1
                    line = f'{match[1]}{key}:{match[3]}{match[4]}"{value}"{match[6]}{end}'
            result.append(line)
        for key in [k for k in vietnamese if k not in used]:
            if EXTRA_OK.search(key):
                if result and not result[-1].endswith("\n"):
                    result[-1] += "\n"
                result.append(f' {key}: "{vietnamese[key]}"\n')
                report["extra"].append(f"{rel}: {key}")
            else:
                report["orphan"].append(f"{rel}: {key}")
        outputs[rel] = BOM + "".join(result).encode("utf-8")

    shutil.rmtree(OUT, ignore_errors=True)
    for rel, data in outputs.items():
        path = OUT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest = {rel: fingerprint(data) for rel, data in outputs.items()}
    MANIFEST.write_text(json.dumps(manifest, indent=0, sort_keys=True) + "\n", "utf-8")
    LOCK.write_text(json.dumps(new_lock, ensure_ascii=False, indent=0, sort_keys=True) + "\n", "utf-8")

    print(f"Đã sinh {len(outputs)} file. Đã dịch {done}/{total} chuỗi.")
    titles = {
        "error": "LỖI cú pháp (giữ tiếng Anh)",
        "warn": "Cảnh báo: chữ hoặc đại từ trong [...] khác bản gốc",
        "term": "Lệch thuật ngữ, cần rà",
        "stale": "English đã đổi, cần rà lại",
        "orphan": "Key không còn trong nguồn",
        "extra": "Key riêng của bản dịch",
    }
    for kind, title in titles.items():
        if report[kind]:
            print(f"\n{title}: {len(report[kind])}")
            print("\n".join("  " + item for item in report[kind][:20]))
    return 1 if report["error"] else 0


if __name__ == "__main__":
    sys.exit(main())
