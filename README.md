# Anime Character Consistency Workbench

Four source-reviewed candidates for planning consistent characters, portrait motion, anime animation, and super-resolution. This is a local-only planning and QA reference, not an inference pipeline.

[日本語](README.ja.md) · [Pinned sources and rights notes](docs/SOURCES.md) · [Visual QA and experiment protocol](docs/QA.md) · [2D and 3D avatar workflow (supplement)](docs/AVATAR_WORKFLOW.md)

```mermaid
flowchart LR
  A[Authorized reference] --> B[Still-image sequence]
  B --> C[Independent identity review]
  C --> D{Choose appropriate motion}
  D -->|Portrait| E[Pose transfer]
  D -->|Anime scene| F[Video generation or interpolation]
  E --> G[Temporal review]
  F --> G
  G --> H[Optional restoration]
  H --> I[Compare before and after]
```

- **StoryDiffusion:** image sequence consistency; video checkpoint is still marked TODO in the reviewed README.
- **LivePortrait:** transfers motion into a portrait; commercial use requires compliant replacement of non-commercial InsightFace weights.
- **AniSora:** separate anime video and mask/interpolation variants; a 12 GB V3.1 variant is reported, not measured here.
- **APISR:** anime super-resolution/restoration. Current code has custom MITNC-1.0 terms; published weights/sample images are academic-only per README. Link/reference only by default.

## Offline planner
Python 3.11+, standard library only. No network, model loads, inference, package installs or file uploads.
```sh
python3 workbench.py validate
python3 workbench.py plan --profile storyboard
python3 workbench.py plan --profile portrait-motion
python3 workbench.py plan --profile anime-video
python3 workbench.py plan --profile research-restoration --purpose research
python3 -m unittest discover -s tests -v
```

All four official repositories, fixed README/LICENSE revisions and latest stable GitHub release metadata where available are recorded in [sources.lock.json](sources.lock.json). Weight/package hashes and deployment rights require separate verification. No actual output, inference, hardware compatibility, quality improvement or commercial clearance is claimed. This repository contains original text and code only; no upstream code, model weights, sample media, or music.
