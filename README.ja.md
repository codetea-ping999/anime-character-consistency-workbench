# Anime Character Consistency Workbench

キャラクターの一貫性、顔の動き、アニメ動画生成・補間、超解像を用途ごとに比較する4候補の集約キットです。推論エンジン本体ではなく、導入判断と検証のための資料・CLIです。

[English](README.md) ・ [固定SHA・用途・ライセンス](docs/SOURCES.md) ・ [品質評価基準](docs/QA.md) ・ [2D・3Dアバター制作（補足）](docs/AVATAR_WORKFLOW.md)

```mermaid
flowchart LR
  A[許諾済み参照素材] --> B[静止画の一貫性]
  B --> C[独立レビュー]
  C --> D{動きの種類}
  D -->|顔| E[ポートレート動作転写]
  D -->|アニメ| F[動画生成・補間]
  E --> G[フレーム間レビュー]
  F --> G
  G --> H[必要時のみ超解像]
  H --> I[補正前後を比較]
```

- **StoryDiffusion**：静止画列で同一キャラの一貫性を狙う。上流READMEでは動画重みTODO。
- **LivePortrait**：元の顔に動作を転写。InsightFace顔検出重みは非商用研究用途、商用には適切な代替が必要。
- **AniSora**：アニメ動画モデル群。V3.1の12GB版報告あり（実測未実施）。
- **APISR**：アニメ超解像。現行コードは独自MITNC-1.0条件、公開重み・サンプルは学術用途限定との記載。初期状態はリンク・参考のみ。

## オフラインで導入案を出す
Python 3.11以上・標準ライブラリのみ。ダウンロード、インストール、モデルロード、生成、外部送信を行いません。
```sh
python3 workbench.py validate
python3 workbench.py plan --profile storyboard
python3 workbench.py plan --profile portrait-motion
python3 workbench.py plan --profile anime-video
python3 workbench.py plan --profile research-restoration --purpose research
python3 -m unittest discover -s tests -v
```

4件の正式上流URL、README/LICENSEの固定SHA、GitHub最新安定Release情報（存在する場合）を確認。各モデル重み・依存・実行環境・商用利用は個別検証が必要です。生成、GPU実測、品質改善、商用適格性判定は未実施です。

顔・音声は本人同意または使用許可のある素材のみ。既存曲や第三者の音源・素材・モデル・上流コードは同梱しません。本リポジトリの独自文書・コードだけMIT。
