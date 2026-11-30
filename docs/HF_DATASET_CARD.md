---
license: cc-by-nc-sa-4.0
tags:
  - robotics
  - humanoid
  - cad
  - open-hardware
  - 3d
pretty_name: Dropbear CAD
---

# Dropbear CAD

The large CAD files of **Dropbear**, an open 3D-printed humanoid, for
[**Hyperspawn/dropbear_hardware**](https://github.com/Hyperspawn/dropbear_hardware). Fetch with its
`python tools/fetch_data.py`, which checks each file's SHA-256 against `data_manifest.json`.

| file | what |
|---|---|
| `v2/Dropbear_v2.glb` | Dropbear v2 (the final actuators, November 2026): the whole robot, 649 parts named body/part, coloured by material, motors by type, millimetres |
| `v1/Assembly/Dropbear.usd` | the v1 assembly as USD |
| `v1/Subassemblies/*/*.fbx` | each v1 subassembly (arms, head, legs, pelvis, torso) as FBX |

The v1 Fusion archive and STEP files are in the GitHub repository (Git LFS).

Licence: CC BY-NC-SA 4.0, noncommercial use only. Sharing and remixing are welcome, with credit and under the same
terms. For commercial use, contact [Hyperspawn](https://hyperspawn.co) (priyanshu@hyperspawn.co). "Dropbear" and
"Hyperspawn" are trademarks.
