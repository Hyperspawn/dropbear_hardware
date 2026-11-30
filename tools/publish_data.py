"""Maintainer tool: hash the large CAD files into data_manifest.json and upload them to Hugging Face.

    python tools/publish_data.py --v2-glb <dropbear_cad>/out/assembly/Dropbear_v2.glb [--manifest-only]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HF_REPO = "Hyperspawn/dropbear-cad"
V1 = ["Assembly/Dropbear.usd", "Subassemblies/Arms/Left-Arm.fbx", "Subassemblies/Arms/Right-Arm.fbx",
      "Subassemblies/Head/Head.fbx", "Subassemblies/Legs/Left-Leg.fbx", "Subassemblies/Legs/Right-Leg.fbx",
      "Subassemblies/Legs/Left-Leg.stl", "Subassemblies/Pelvis/Pelvis.fbx", "Subassemblies/Torso/torso.fbx"]
GROUPS = {"v2": "Dropbear v2, the whole robot as one GLB: 649 parts named body/part, coloured by material "
                "(motors by type), millimetres, from dropbear_cad tools/export_assembly.py",
          "v1": "v1 exports: the assembly as USD, each subassembly as FBX (and the left leg as STL)"}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        while b := fh.read(1 << 22):
            h.update(b)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    ap.add_argument("--v2-glb", required=True)
    ap.add_argument("--manifest-only", action="store_true")
    a = ap.parse_args()
    items = [("v2", "v2/Dropbear_v2.glb", "Assembly/v2/Dropbear_v2.glb", Path(a.v2_glb))]
    items += [("v1", f"v1/{p}", p, ROOT / p) for p in V1]
    files = [{"group": g, "hf": hf, "dst": dst, "bytes": src.stat().st_size, "sha256": sha256(src)} for g, hf, dst, src in items]
    man = {"schema": "dropbear-data-v1", "hf_repo": HF_REPO, "hf_repo_type": "dataset", "default_groups": ["v2"],
           "groups": GROUPS, "files": files}
    (ROOT / "data_manifest.json").write_text(json.dumps(man, indent=1) + "\n", encoding="utf-8")
    print(len(files), "files", sum(f["bytes"] for f in files) / 2**20, "MB")
    if a.manifest_only:
        return 0
    from huggingface_hub import CommitOperationAdd, HfApi

    api = HfApi()
    api.create_repo(HF_REPO, repo_type="dataset", exist_ok=True)
    ops = [CommitOperationAdd(path_in_repo=hf, path_or_fileobj=str(src)) for _, hf, _, src in items]
    ops.append(CommitOperationAdd(path_in_repo="README.md", path_or_fileobj=str(ROOT / "docs/HF_DATASET_CARD.md")))
    ops.append(CommitOperationAdd(path_in_repo="data_manifest.json", path_or_fileobj=str(ROOT / "data_manifest.json")))
    api.create_commit(HF_REPO, repo_type="dataset", operations=ops, commit_message="Dropbear CAD: v2 assembly + v1 exports")
    print(f"uploaded to https://huggingface.co/datasets/{HF_REPO}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
