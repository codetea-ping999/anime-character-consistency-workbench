# Reusable character avatars / 再利用可能なキャラクターアバター

Two complementary routes for the character-consistency workflow. A reusable editable model can be a better baseline than regenerating an entire character for each shot. These are supplemental references, not additional entries in the four-model source catalog, and have not been installed, executed, benchmarked or integrated.

## A. One-image 2D mesh avatar / 1枚絵から2Dメッシュ

Reference: [AIエージェントポラリス, note article](https://note.com/ai_polaris/n/n7d83a61b5219), published 2026-12-21 as reported in the article review.

The published case describes building a layered avatar from a single reference, with many independently deformable parts, expression/hand/mouth controls and transparent output. The author reports Apple Silicon use. This is a reported example, not an independent reproduction, supported platform claim or measured benchmark.

The article describes using Gemini API to create examples and complete hidden portions of the original reference. Any such API process is external data transmission: before proceeding, separately review applicable image/likeness permission, retention and data-use terms, credentials, costs and transfer scope. An alternative local process would need to be evaluated separately; no cloud submission is needed for the initial QA plan.

The article points to a distribution channel via official LINE. Its package, exact versions, license, access/distribution terms, dependencies and scripts have not been independently verified. No contact with LINE, package download, registration, or external upload was performed. Do not infer a redistributable license or production-ready tool from the article.

### 2D acceptance checklist

1. Freeze the authorized original image (dimensions and hash); preserve its visible pixels. Define normalized landmarks for silhouette, eyes, jaw, clothing and distinctive features.
2. Separate the layers, z-order, alpha edges and joints as editable parts. Treat reconstructed hidden regions as hypotheses, not original art. Recompose a neutral pose and compare with the original before retouching.
3. Start with a restricted range of head movement, eyes, blinking and mouth shapes. Inspect mesh inversion, extreme stretch, part-edge seams and occlusion. Reject or correct the offending region only; preserve the baseline.
4. Add arm/fingers, clothing and hair only after the preceding checks; use bounded pose parameters and repeated clips to identify jitter, alpha fringe, intersections and skin/clothing drift.
5. Verify actual frame count, fps, alpha behavior, output/reload, playback consistency and expression timing. Save an editable source, test pose parameters, rendered inspection frames and failure report separately.
6. A custom mesh format and transparent animation do **not** establish Live2D Cubism compatibility. Actual Cubism-native file/model import, export and playback must be verified independently before claiming a Cubism result. Do not infer a complete side/back view, full rotation, or articulated gait from one frontal still.

## B. Editable 3D Blender character / 編集可能な3Dキャラクター

Reference: [CheshireMew/character-3d](https://github.com/CheshireMew/character-3d), [reviewed README](https://github.com/CheshireMew/character-3d/blob/5b5115cb8fca28b7c9dc37fa9e4d878d5b449695/README.md), [license](https://github.com/CheshireMew/character-3d/blob/5b5115cb8fca28b7c9dc37fa9e4d878d5b449695/LICENSE).

Fixed source revision: `5b5115cb8fca28b7c9dc37fa9e4d878d5b449695`. GitHub license detection and README describe MPL-2.0 for the skill, scripts and supporting documentation. The demonstration character design, reference art, rendered images and example handbook have separate terms; third-party base models require individual checking. Latest stable GitHub release metadata was not returned in the source review.

The README describes a workflow for an Agent Skills-compatible assistant with image understanding and local Blender/Python operations. It is not a standalone learned image-to-3D model and is not established as exclusive to any particular agent (including Muse). It can start from reference art or a prior editable model and supports iteration on parts and inspection renders. Actual availability, compatibility and results depend on agent capabilities, Blender setup and human review.

### 3D acceptance checklist

1. Use authorized front, side and rear references where available. Normalize scale, camera direction and view; document missing/back-inferred geometry. Preserve the original source, create a separate working version and record units/axes.
2. Compare a neutral clay/gray material render against each aligned reference. Keep silhouette and geometry review distinct from material, lighting and stylistic preferences.
3. Report silhouette intersection-over-union (IoU), normalized landmark/head/body proportions, curve profiles and shape discrepancy by individual feature. Without a reference scale, use relative measurements rather than claiming millimetre-level absolute accuracy. No single similarity score is a visual pass.
4. Change only the identified issue on an editable version. Compare the same viewpoints and same camera before/after; keep rejected versions for evidence. Inspect orbit views and not only the front.
5. Validate actual mesh topology, normals, material and texture links, object scale/axes, rig integrity, collisions and pose deformation. Check editable Blender source and independent GLB/FBX export/re-import. Animation/squash-stretch/cloth or fluid effects are separate stages, not proof that the neutral sculpt is correct.
6. Keep local file and tool permissions minimal. External generation/asset services, model downloads and package execution require separate review and explicit authorization. Do not upload original or private references without permission.

Further implementation-oriented source catalog: [Blender Character Workbench](https://github.com/codetea-ping999/blender-character-workbench). This is a related, independent reference project, not a dependency or evidence that the two projects run together.

## Choose the right route

| Question | 2D layered avatar | Editable 3D character |
| --- | --- | --- |
| Main target | face expressions, lip sync, bounded illustrated poses | multi-view shape, rigged or editable mesh, game/video asset |
| Required input | authorized frontal art with layer boundaries/missing-area plan | multiple authorized views when available; mark inferred regions |
| Quality checks | neutral recompose, landmarks, layer order, mesh deformation, alpha | aligned silhouette, landmarks, topology, materials and actual re-import |
| Claim not established | Cubism-native compatibility, full rotations, walking | exact 3D geometry from one drawing, automatic production quality, rig and animation from modeling alone |
| Risk to check | Gemini external transfer, LINE distribution/rights unknown | MPL-2.0 scope, example-art exclusions, base assets, tool rights |

Both routes need original or authorized reference assets, consent for identifiable people/voice and a no-automatic-upload policy. No actual asset generation, inference, model training, music creation or publication of media was performed for this reference.

## 日本語：採用判断と検証手順

### A. 2Dアバター案

[1枚絵の作例記事](https://note.com/ai_polaris/n/n7d83a61b5219)（2026-12-21との記載）では、元絵をパーツに分け、個別メッシュ・表情や指・口の操作、透明背景出力を行う例が説明されている。Apple Siliconでの作者報告はあるが、独立実測ではない。独自メッシュの編集・出力と真正Live2D Cubism（MOC3の生成・互換性・再生）は別の検証項目。全身回転・裏側の再現や歩行を保証しない。

見本や隠れ領域にGemini APIを用いる説明があり、画像等を外部へ送る前に本人同意・素材利用権・保持・学習用途・費用の確認が必要。公式LINE経由とされる配布の条件、ライセンス、実パッケージ・依存は未確認。問い合わせ、登録、取得、画像送信は行っていない。

1. 元画像を固定（ハッシュ・寸法）し、目・顎・髪・衣服・輪郭を正規化座標で記録。
2. レイヤー順、透過境界、隠れ部分を分離し、元絵を上書きしない。復元推測と元画像の見える部分を明確に分け、ニュートラル再合成の差を確認。
3. 頭・瞬き・口・表情の小さな変形から開始。裏返り・伸長・継ぎ目・貫通・チラつきは差し戻し。
4. 承認後に腕・指・服・髪を追加。実際に再生・書き出し・再読込を検査。編集用データ、検証画像・パラメーター、失敗例を保存。

### B. Blender 3Dアバター案

[character-3d](https://github.com/CheshireMew/character-3d) の固定SHA `5b5115cb8fca28b7c9dc37fa9e4d878d5b449695`。上流READMEはAgent Skills対応、画像参照とBlender/Python等のローカル操作が可能なエージェントを対象とする。Muse専用とする根拠はない。単体推論モデルではなく、造形・参照比較・レビューを段階化する手順。既存モデルを修正する流れも含む。MPL-2.0はスキル・スクリプト・文書の範囲であり、例示キャラクター・原画・レンダー・第三者素材は別条件。

1. 正面・側面・背面を同じスケール・向きで正規化し、推測した領域と原資料を区別。
2. 編集可能な作業コピーで、Clay/灰色の同一画角レンダーから造形を先に独立評価。素材・色・照明は別工程。
3. 輪郭IoU、ランドマークの全高比、曲率・部位別の差を参照と比較。実寸のない原画から絶対mmの一致を主張しない。
4. 問題部位だけ修正し各版を残す。位相・法線・リグ・貫通・質感と書き出し後の再読込・表示を検証。軟体や物理などは造形合格後。
5. 関連の [Blender Character Workbench](https://github.com/codetea-ping999/blender-character-workbench) も独立した参考として活用。接続・実行・統合は未検証。

以上は新しい制作物を実行する前の検証設計。記事本文、スキル、原画、提供モデル、音源を転載・取得していない。外部との通信・同意・利用条件の確認は実行前の別工程とする。
