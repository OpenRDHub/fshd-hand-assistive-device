# OpenHandAid · Open 3D-Printed Hand-Extension Assistive Device

[中文（主文档 / Primary）](README.md) · **English**

> [!WARNING]
> **Not a medical device.** OpenHandAid is an everyday assistive device intended to lower the effort of lightweight tasks (holding a cup, eating, typing). It does not restore muscle function or replace medical, rehabilitation, or professional advice. Discontinue immediately if pain, numbness, or persistent skin marks occur.

## Quick Overview

- **Target community**: people living with FSHD, CMT, MG, ALS, and related hand-muscle weakness.
- **Initiator**: Khub Rare Disease Open Source Community (`OpenRDHub`).
- **Current public baseline**: `v3.0` (`models/stl/*.stl` + `models/bambu-studio/openhandaid-public-v1.3mf`, PETG + TPU 95A, 0.20 mm layer height, 2 walls, 15% infill, ~2.3 h print time; sliced filament ~30.6 g pending re-check; finished net weight pending scale verification).
- **Known open challenges**: pressure marks after ~45 min, independent one-handed donning/doffing, rubber-band fatigue, and low-barrier sizing documentation.

## Multi-Layer Licensing & IP Stewardship

| Scope | License / Terms |
|---|---|
| Mainline hardware models, slicer profiles & docs (`models/`, `docs/`) | **CC BY-NC 4.0** (attribution required, non-commercial; commercial use requires separate written authorization) |
| Automation scripts & workflows (`scripts/`, `.github/workflows/`) | **MIT** |
| Sub-solutions & external derivative repos (`solutions/`, `links.json`) | Individually declared per solution (e.g., `CC BY-NC 4.0`, `MIT`, `Apache-2.0`, `GPL-3.0`) |
| Trademarks / names (`KhUB`, `OpenHandAid`) | **Not** licensed with the hardware files |

Public v3.0 assets are held in stewardship by the **Tiangong Kaiwu Open Source Foundation** (2026-02-28 donation agreement; subsequent third-party contributions require separate written confirmation before publication or stewardship).

## Repository Guide (Primary Documentation in Chinese)

- **Models & printing**: [`models/`](models/README.md) · [MakerWorld page](https://makerworld.com.cn/zh/models/2005480-kai-yuan-shou-zhan-fu-zhu-shou-tao)
- **Attribution & partners**: [`CONTRIBUTORS.md`](CONTRIBUTORS.md) · [`NOTICE.md`](NOTICE.md)
- **Version mapping**: [`VERSIONS.md`](VERSIONS.md)
- **Contributing & IP/i18n rules**: [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`docs/ip-and-attribution-guide.md`](docs/ip-and-attribution-guide.md)
- **Language note**: Chinese documents are the **single source of truth**. To keep governance and safety terms accurate without drift, full-repository translation is not maintained; PR titles, branch names, commit messages, and filenames use English.

## English PR & Contribution Basics

- Use **English** for branch names (`feat/...`, `fix/...`, `docs/...`), commit messages (Conventional Commits), PR titles, and filenames.
- PR descriptions and Issues may be written in **Chinese or English**.
- Do not upload unconfirmed internal deliverables, personal patient data, or unconsented photos/videos.
