# Acceptance gates / 合格基準

This protocol intentionally separates still-image fidelity, motion, temporal consistency, and restoration. A model name or a successful process exit is not visual evidence.

| Gate | Evidence | Reject or review |
| --- | --- | --- |
| Scope and rights | versioned reference sheet, permission record, source hashes, exact model and checkpoint licenses | unauthorized likeness/voice, protected assets, ambiguous training/output rights or unapproved transfer |
| Still identity | same reference, fixed prompts and seed; front/side, expression, costume, eye/hair palette and key landmarks | identity drift, costume swap, silhouette or jaw distortion, unreviewed hand geometry |
| Portrait motion | same source pose and permitted driving clip; inspect eyes, mouth, expression, added occlusion and yaw | source identity lost, anatomical distortions, incorrect expression, out-of-frame face |
| Animation/interpolation | paired frames at fixed times, decoded count/fps; review start/end and occlusion transitions, hand/contact continuity | missing frames, implausible motion, reversed limb, warp/flicker, duplicated limbs |
| Restoration | paired source/output at aligned crop; inspect line art, thin strokes, outline, face detail, palette and motion | invented facial features, ringing, double edges, detail loss or temporal shimmer |
| Final | candidate metadata, runtime logs, resolution, fps, duration, generation time, measured peak memory, review artifact | silent model substitution, unsupported hardware, actual output absent, rights unresolved |

## Repeatable measurement design

Start with synthetic, original or authorized character art and short clips. Keep target resolution, seed where supported, model/adapter versions, prompts, conditioning images, denoise, decoding and output format fixed during a comparison. Use 3–5 prompts/poses and repeated seeds; report failures and sample count rather than handpicking results.

- **Geometric identity:** aligned landmarks and silhouette overlap, normalized by reference size; compare multiple poses; manual annotation can be preferable for stylized faces. Identity embeddings can be unreliable for anime and carry model/privacy conditions. If used, keep local, choose permitted checkpoints, and report calibration and failure cases.
- **Temporal quality:** inspect fixed intervals plus transition edges, duplicate/drop counts and frame ordering. Optical-flow residual or feature drift may support diagnosis on comparable, visible regions only. Deliberate movement and occlusion must not be mistaken for defects.
- **Interpolation:** compare held-out actual frames versus prediction under the same mask, timestamps and resolution. Pixel metrics (PSNR/SSIM) can supplement visual inspection but not substitute for it. Report temporally inconsistent artifacts explicitly.
- **Upscaling:** keep an authorized higher-resolution reference for synthetic degradation if available. Compare PSNR/SSIM on matched crop and scale, plus manual line/face/palette review; no ground truth means no fidelity claim. Assess video shimmer separately, because single-image super-resolution can amplify flicker.
- **Performance:** actual hardware/backend, precision, output sizes and frame counts, load/inference/export times, memory peak, repeatability and errors; estimates labeled. Do not infer a 16 GB NVIDIA or M1 Max pass from an upstream VRAM claim.

## Rights, privacy, and execution

- Code, model, adapter, dataset, dependency and sample-output licenses are distinct. Do not assume GitHub metadata conveys model rights. APISR current MITNC-1.0 is not the usual MIT grant; avoid use by excluded parties, respect historical separate grants, and do not assume published academic weights permit commercial use. This kit links to it, not the underlying code or weights.
- LivePortrait includes InsightFace models restricted to non-commercial research. A commercial trial requires independently authorized alternatives and a compatible workflow; no blanket approval is implied. Review every other weight and model notice.
- For AniSora, verify exact V2/V3/V3.x/anymask weight terms and upstream base model. Benchmark access has separate agreements. StoryDiffusion's video model availability is not established by the paper or example clips.
- Disable unreviewed automatic downloads, remote inference endpoints and public Gradio links; test inside isolated environments with synthetic fixtures and no private documents. Do not upload faces, motion videos, embeddings, voice, API keys or proprietary art. Model files may be untrusted: require provenance, hashes, safe formats and dependency review before use.
- Do not generate impersonations or nonconsensual depictions of identifiable people. If audio is later added, use original or user-supplied authorized material only. No existing song reconstruction, audio retrieval or generation is undertaken by this workbench.

## 日本語の判断基準

同じ入力・画角・シード・出力寸法で一つずつ比較。静止画の顔・服・シルエットが合うか、動画の目・手・関節・遮蔽・チラつき、補間の前後、超解像による線の二重化や顔の変化を独立採点。顔特徴量はアニメ特有の誤差・個人データの取扱いを確認。PSNR/SSIMは正解画像がある時だけ補助指標として扱い、見た目や同一性を保証しない。時間・ピークメモリ・fpsを実機測定し、原画・出力・失敗例を並べて人間が最終判断する。
