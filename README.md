<p align="center"><img src="Images/v2/closeups.jpg" alt="Every re-made motor mount of Dropbear v2" width="100%"></p>

# dropbear_hardware

Dropbear's master CAD: the full assembly and every subassembly, v2 in front, v1 behind.

[Dropbear](https://github.com/Hyperspawn/Dropbear) › Hardware › **dropbear_hardware**

[![code: PolyForm Noncommercial](https://img.shields.io/badge/code-PolyForm%20Noncommercial%201.0-1f6feb)](LICENSE) [![assets: CC BY-NC-SA 4.0](https://img.shields.io/badge/assets-CC%20BY--NC--SA%204.0-8250df)](LICENSE-ASSETS)
 ![Dropbear v2](https://img.shields.io/badge/Dropbear-v2-0d1117)

Dropbear's master CAD: the full assembly and every subassembly. **v2** (November 2026, the final actuators) comes
first; v1, the 2025 Fusion design it was built from, follows below.

## v2: the final actuators

<p align="center"><img src="Images/v2/motors_front.jpg" width="40%" alt="Dropbear v2, motors coloured by type">
<img src="Images/v2/motors_back.jpg" width="40%" alt="Dropbear v2 from the back"></p>

v2 puts MyActuator's own 3D models of the new motors (10 X8-120, 4 X10-200, 4 X6-60) on the joint axes. Every bracket
they touch is re-made, 8 printed parts become machined 7075 aluminium (the 4 ankle cranks and 4 hip hubs), and ankle motor B moves 10 mm out. Why each
motor: [Dropbear versions/v2](https://github.com/Hyperspawn/Dropbear/blob/main/versions/v2/README.md).

| File | What | Get it |
|---|---|---|
| `Assembly/v2/Dropbear_v2.glb` | the whole v2 robot: 649 parts named body/part, coloured by material, motors by type, millimetres | `python tools/fetch_data.py` (128 MB, Hugging Face) |
| `v2/` parts | the 56 changed printed parts, 8 machined, 16 re-machined, ready to make | [dropbear_printables v2](https://github.com/Hyperspawn/dropbear_printables/tree/main/v2) |
| how it was made | official motor models, re-made brackets, finite elements, moving-parts check | [dropbear_cad](https://github.com/Hyperspawn/dropbear_cad) |

<p align="center"><img src="Images/v2/closeups.jpg" width="100%" alt="Every re-made motor mount"></p>

v2's changes were made on the meshes with exact booleans (manifold3d), not yet in the Fusion source. To bring a
changed part into Fusion, import its STL from dropbear_printables `v2/` (millimetres; the table there names the part
it replaces).

## v1 (2025): the Fusion design

The v1 Fusion archive and STEP files are here through Git LFS (`git lfs pull`). The USD of the assembly and an FBX per
subassembly are on Hugging Face: `python tools/fetch_data.py --groups v1`.

### Structure

#### `Assembly/`
- Full robot CAD as `.step` and `.f3z` (Fusion 360 archive with materials)

#### `Subassemblies/`
Modular mechanical parts, structured by limb:
- `arms/`: Left & Right arms, Altair Inspire model, and finger prototypes
- `head/`: Full head unit (Also refer [Neck Assembly](https://github.com/robit-man/Dropbear-Neck-Assembly))
- `legs/`: Left & Right legs
- `pelvis/`: Central connector to legs and torso
- `torso/`: Main structural housing and spine

#### `Images/`
Rendered PNG views for quick reference, docs, or presentations

---

### Design notes

- Designed using **Fusion 360** and exported to **STEP**, **STMOD**, and **USDZ** formats.
- All parts are either:
  - 3D-printable (refer to [Dropbear Printables](https://github.com/Hyperspawn/dropbear_printables))
  - CNC-machinable
  - Or can be sourced locally (refer to [Dropbear BOM](https://github.com/Hyperspawn/dropbear_bom))

---

### Use cases

Dropbear is designed as a general-purpose humanoid platform — open, modular, and adaptable. While industry leaders like **Tesla Optimus**, **Figure 01**, and **Unitree H1** are building proprietary systems, Dropbear aims to democratize access to advanced robotic hardware.

#### Research and development
- Robotics labs can prototype motion planning, control algorithms, or RL policies on an open humanoid.
- Serves as a physical benchmark alongside MuJoCo or Isaac Sim simulations.

#### Education
- Universities and teaching labs can use Dropbear as a full-stack robotics teaching platform — from mechanical design to high-level control.

#### Embodied AI
- Seamless integration with vision-language models (VLMs), LLMs, and RL agents makes it ideal for testing embodied AI policies.

#### Makers
- Hackers, builders, and small teams can build humanoid systems without million-dollar labs or locked-down hardware stacks.

#### Sim to real
- Use with ROS2, Gazebo, and MuJoCo for sim2real experimentation.
- Easily export components for real-world deployment with custom firmware and electronics.


---

## 🧰 Dependencies

- **Fusion 360** (preferred for full assembly with materials)
- **Altair Inspire** (for structure validation + simulation)
- **FreeCAD** / **SolidWorks** (for STEP access)

---

## 📬 Contributing

Got a better frame layout, hand mechanism, or weight optimization? Fork and PR! Open source robotics gets better with shared iterations.

---

Dropbear is part of the **Hyperspawn** platform — building free, advanced, embodied systems for the world.

## How it fits

Part of **Hardware** (CAD, printed parts, BOM, electronics and firmware). Hub: [dropbear_hardware](https://github.com/Hyperspawn/dropbear_hardware). Neighbours: [dropbear_cad](https://github.com/Hyperspawn/dropbear_cad), [dropbear_carapace](https://github.com/Hyperspawn/dropbear_carapace), [dropbear_printables](https://github.com/Hyperspawn/dropbear_printables), [dropbear_bom](https://github.com/Hyperspawn/dropbear_bom), [dropbear_electronics](https://github.com/Hyperspawn/dropbear_electronics), [dropbear_firmware](https://github.com/Hyperspawn/dropbear_firmware), [Dropbear-Neck-Assembly](https://github.com/Hyperspawn/Dropbear-Neck-Assembly), [dropbear-feet](https://github.com/Hyperspawn/dropbear-feet).
The whole ecosystem: [Dropbear](https://github.com/Hyperspawn/Dropbear) (start there) · docs: [dropbear_docs](https://github.com/Hyperspawn/dropbear_docs).

## Credits

Designed by Hyperspawn and Pointblank LLC in Fusion 360. v2 assembly exported by dropbear_cad from the final CAD.

## Licence

Code: [PolyForm Noncommercial 1.0.0](LICENSE). Everything else (CAD, models, docs, images, video, data, weights): [CC BY-NC-SA 4.0](LICENSE-ASSETS). Noncommercial use, sharing and remixing are welcome; commercial use needs a license from [Hyperspawn](https://hyperspawn.co) (priyanshu@hyperspawn.co). Files published here before 2026-11-30 keep the MIT licence they were published under (LICENSE-2025). "Dropbear" and "Hyperspawn" are trademarks: see [TRADEMARKS.md](TRADEMARKS.md).
