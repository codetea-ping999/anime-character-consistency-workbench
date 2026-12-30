# Pinned source review / 固定ソース一覧

Reviewed UTC: 2026-12-30T15:24:56+00:00

License column = GitHub repository detection; actual reviewed LICENSE may specify custom restrictions. A non-prerelease release is not proof of runtime stability or commercial permission. None means no latest release returned.

## [HVision-NKU/StoryDiffusion](https://github.com/HVision-NKU/StoryDiffusion)
- Source: [8de45e424887](https://github.com/HVision-NKU/StoryDiffusion/blob/8de45e424887766fdd84dc917436ff8605f00149/README.md); [LICENSE](https://github.com/HVision-NKU/StoryDiffusion/blob/8de45e424887766fdd84dc917436ff8605f00149/LICENSE); GitHub license detection: `Apache-2.0`.
- Latest GitHub release: none returned.
- Purpose: Consistent image sequence using self-attention; video motion predictor described, but pretrained video weights marked TODO. / 一貫性のある画像列を生成。動画用motion predictorの記述はあるが事前学習動画重みはTODO。
- Runtime note: Python >=3.8; upstream low-VRAM demo tested on 24 GB A10 and expects >20 GB; SD1.5/SDXL-based variants. No local trial. / Python 3.8以上。低VRAMデモはA10 24GBで検証、20GB超を想定。SD1.5/SDXL系。実測なし。
- Rights: Apache-2.0 repository; separately review chosen base model, adapters and video checkpoints. Do not assume video inference works. / コードApache-2.0。使用する基盤モデル・LoRA等・動画重みは個別確認。動画動作未確認。

## [KlingAIResearch/LivePortrait](https://github.com/KlingAIResearch/LivePortrait)
- Source: [9b294b3d0536](https://github.com/KlingAIResearch/LivePortrait/blob/9b294b3d0536135442ea73cb01e6cb3ca7029dd3/readme.md); [LICENSE](https://github.com/KlingAIResearch/LivePortrait/blob/9b294b3d0536135442ea73cb01e6cb3ca7029dd3/LICENSE); GitHub license detection: `NOASSERTION`.
- Latest GitHub release: none returned.
- Purpose: Animate a source portrait using a driving video; stitching/retargeting, not identity-preserving generation of whole bodies or unrelated scenes. / 元ポートレートに駆動動画の動きを転写。全身・別構図の同一性生成を保証するものではない。
- Runtime note: Python 3.10 setup; Linux/Windows NVIDIA paths; human Apple Silicon path with MPS fallback, slower per README. Animals mode not supported on macOS. / Python 3.10手順。Linux/Windows NVIDIA。人物Apple Silicon MPS fallbackあり、README上は低速。macOS動物モード非対応。
- Rights: MIT code with InsightFace notice: face detection weights are non-commercial research only; commercial use needs appropriately licensed replacement. Verify remaining weights and motion data rights. / MITコード＋InsightFace注意。顔検出重みは非商用研究限定、商用時は適切な条件の代替が必要。他の重み・駆動素材も確認。

## [bilibili/Index-anisora](https://github.com/bilibili/Index-anisora)
- Source: [6cdce3a17548](https://github.com/bilibili/Index-anisora/blob/6cdce3a17548d7ff0f2e05978469f134da25e68e/README.md); [LICENSE](https://github.com/bilibili/Index-anisora/blob/6cdce3a17548d7ff0f2e05978469f134da25e68e/LICENSE); GitHub license detection: `Apache-2.0`.
- Latest GitHub release: none returned.
- Purpose: Anime video model family: image-to-video, arbitrary-frame or masked variants, interpolation described. Version-specific functions differ. / アニメ動画モデル群。画像→動画・任意フレームやマスク版、補間の記述。バージョンで機能が異なる。
- Runtime note: README reports V3.1 12 GB VRAM distribution and V3.2 eight-step inference; distinct packages, no local GPU measurement or generic MPS claim. / README上、V3.1の12GB VRAM版とV3.2の8ステップ推論は別配布。実GPU・MPSの検証なし。
- Rights: Apache-2.0 repository; README announces Apache-2.0 weights for V2/V3. Verify exact selected checkpoint, Wan base and other components; separate benchmark access terms. / コードApache-2.0。V2/V3重みApache-2.0との告知あり。選択版の重み・Wan基盤・他コンポーネント、ベンチ配布条件は個別確認。

## [Kiteretsu77/APISR](https://github.com/Kiteretsu77/APISR)
- Source: [b26d6de3dd53](https://github.com/Kiteretsu77/APISR/blob/b26d6de3dd539df87badda188fe4e7fa8d26edfc/README.md); [LICENSE](https://github.com/Kiteretsu77/APISR/blob/b26d6de3dd539df87badda188fe4e7fa8d26edfc/LICENSE); GitHub license detection: `NOASSERTION`.
- Latest GitHub release: [v0.3.0](https://github.com/Kiteretsu77/APISR/releases/tag/v0.3.0) at `6cad632829734d6b2cb398689c7c4b5a64f52617`.
- Purpose: Anime-specific super-resolution/restoration; not an identity correction or guaranteed temporally coherent video system. / アニメ用超解像・復元。同一性修正・動画時間方向の一貫性を保証する機能ではない。
- Runtime note: Python 3.10 and CUDA 11.8 PyTorch 2.1.1 setup in README. Regular inference and 2x/4x weights; Gradio automatically downloads weights and downsamples to 720p. / Python 3.10・CUDA11.8/PyTorch2.1.1手順。通常推論と2x/4x重み。Gradioは自動DL・720p縮小。
- Rights: Current original code MITNC-1.0 custom exclusion terms, not standard MIT; earlier grants remain. Published model weights/sample media are academic-only per README. Link/reference only; no commercial adoption without separate rights. / 現行独自コードはMITNC-1.0除外条項付き（通常MITでない）、既存許諾は維持。README上、公開重み・サンプルは学術用途限定。リンク参照のみ、別許諾なし商用導入しない。
