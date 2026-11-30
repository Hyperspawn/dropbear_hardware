"""Download the CAD files too big for git (listed in data_manifest.json), checking each one's SHA-256.
Python standard library only: no account, no extra packages.

    python tools/fetch_data.py                       the v2 assembly (GLB, 128 MB)
    python tools/fetch_data.py --groups all          + the v1 exports (USD, FBX per subassembly)
    python tools/fetch_data.py --list                what each group holds

Files come from the Hugging Face dataset Hyperspawn/dropbear-cad. The v1 Fusion and STEP files are in this
repository through Git LFS (git lfs pull).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data_manifest.json"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while b := fh.read(1 << 22):
            h.update(b)
    return h.hexdigest()


def url_of(m: dict, f: dict) -> str:
    if f.get("url"):
        return f["url"]
    kind = "datasets/" if m.get("hf_repo_type", "dataset") == "dataset" else ""
    return f"https://huggingface.co/{kind}{m['hf_repo']}/resolve/main/{urllib.parse.quote(f['hf'])}"


def get(url: str, dst: Path, size: int) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "dropbear-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r, open(tmp, "wb") as out:
        done = 0
        while chunk := r.read(1 << 20):
            out.write(chunk)
            done += len(chunk)
            if size > 8 << 20:
                print(f"\r  {dst.name}: {done / size:5.0%}", end="", flush=True)
    if size > 8 << 20:
        print()
    tmp.replace(dst)


def main() -> int:
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    ap.add_argument("--groups", default=",".join(m["default_groups"]), help="comma list, or 'all'")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    groups = {f["group"] for f in m["files"]}
    if a.list:
        for g in sorted(groups):
            fs = [f for f in m["files"] if f["group"] == g]
            print(f"{g:10s} {len(fs):5d} files {sum(f['bytes'] for f in fs) / 2**20:8.1f} MB   {m['groups'].get(g, '')}")
        return 0
    want = groups if a.groups == "all" else set(a.groups.split(","))
    unknown = want - groups
    if unknown:
        raise SystemExit(f"unknown groups {sorted(unknown)}; known: {sorted(groups)}")
    todo = [f for f in m["files"] if f["group"] in want]
    total = sum(f["bytes"] for f in todo)
    print(f"{len(todo)} files, {total / 2**20:.0f} MB, groups {sorted(want)}")
    bad = []
    for i, f in enumerate(todo, 1):
        dst = ROOT / f["dst"]
        if dst.is_file() and dst.stat().st_size == f["bytes"] and sha256(dst) == f["sha256"]:
            continue
        print(f"[{i}/{len(todo)}] {f['dst']}")
        get(url_of(m, f), dst, f["bytes"])
        if sha256(dst) != f["sha256"]:
            bad.append(f["dst"])
            print(f"  checksum mismatch: {f['dst']}", file=sys.stderr)
    if bad:
        print(f"{len(bad)} files failed their checksum; delete them and run again", file=sys.stderr)
        return 1
    print("done: every file present and verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
