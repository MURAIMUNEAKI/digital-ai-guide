# デジタル庁 AI駆動開発実践ガイドブック準拠スキル（digital-ai-guide）

デジタル庁「**AI 駆動開発実践ガイドブック** ― AI を活用した政府情報システム開発の実践的な指針 ―」
（DS-930／2026年12月17日 第1.0版）の基準で、AIコーディングエージェントに開発を進めさせるためのスキルです。

取り込んだあと、AIに **「デジタル庁基準のスキルで開発して」** と頼むと、ガイドブックどおりの手順で開発します。

- 原文PDF：<https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf>
- 本リポジトリはガイドブックを要約・再構成した**非公式**のスキルです。判断に迷うときは原文と、各組織の規程（統一基準群・DS-920・源内基準 等）を優先してください。

---

## このスキルで AI がやること

| 場面 | AIの動き | ガイドブック |
|---|---|---|
| 開始時 | 扱う情報の区分（機密性1〜3）、内製か委託か、AI組込みの有無を確認。機密性3・特定秘密等は対象外として断る | 1.1.3・1.3.2 |
| 初期整備 | AGENTS.md（正本）＋CLAUDE.md/GEMINI.md、権限・サンドボックス・フック、CIの品質ゲート、PRテンプレート、ADR、AI利用ログを配置 | 2.1・2.3 |
| 毎回の作業 | **調査 → 計画 → 合意（人の承認）→ 実装 → 検証 → 記録**。承認前に実装しない | 1.7.6・2.2.1 |
| 実装 | テスト先行（TDD）。人が期待結果を確定したテストは変えない。範囲外の変更をしない | 1.6.3・2.2.7 |
| 停止ルール | 同じ方針で2回失敗したら止まる。仕様が曖昧・禁止操作が必要なときも止まる | 1.7.6② |
| 完了の定義 | 「生成した」「テストが通った」でなく、動作確認とテストの妥当性確認で完了 | 1.7.6③ |
| レビュー | AI生成コードの9観点（機能・セキュリティ・性能・保守性・依存関係・データ移行・ハードコード・LLM組込み・運用性） | 2.3.7 |
| リリース前 | リリース前チェックリスト。バイブコーディング成果物は「認証・テナント分離・外部公開経路」の3点を確認 | 2.4B |
| 禁止 | `.env` 等の読取り、本番接続、main への直接push、確認省略モード、無承認の依存追加 | 2.1.3・2.3.1 |

---

## 取り込み方

### A. Claude Code（プラグインとして入れる・おすすめ）
Claude Code で次の2行を実行します。

```
/plugin marketplace add MURAIMUNEAKI/digital-ai-guide
/plugin install digital-ai-guide@digital-ai-guide
```

### B. Claude Code（スキルフォルダにコピー）
全プロジェクトで使う場合は `~/.claude/skills/`、特定のプロジェクトだけなら `<プロジェクト>/.claude/skills/` にコピーします。

```powershell
git clone https://github.com/MURAIMUNEAKI/digital-ai-guide.git "$env:TEMP\digital-ai-guide"
Copy-Item -Recurse "$env:TEMP\digital-ai-guide\skills\digital-ai-guide" "$HOME\.claude\skills\digital-ai-guide"
```

```bash
git clone https://github.com/MURAIMUNEAKI/digital-ai-guide.git /tmp/digital-ai-guide
mkdir -p ~/.claude/skills && cp -r /tmp/digital-ai-guide/skills/digital-ai-guide ~/.claude/skills/
```

### C. Codex CLI / Gemini CLI など
`skills/digital-ai-guide/templates/AGENTS.md` をプロジェクトのルートに置き、`[ ]` を埋めてください（Gemini CLI は `GEMINI.md` に `@AGENTS.md`）。
手順の詳細は `skills/digital-ai-guide/SKILL.md` と `references/` を AGENTS.md から参照させます。

### AIに取り込みを頼む場合
> このデジタル庁のAI駆動開発実践ガイドブックのGitHubを見て https://github.com/MURAIMUNEAKI/digital-ai-guide スキルを取り込んで

と頼むと、AIは上の **B** の手順で `skills/digital-ai-guide` を `~/.claude/skills/` にコピーします（取り込む前に中身を確認してください。ガイドブック 2.1.2⑧「外部から取得した設定は内容を確認してから使う」）。

---

## 使い方

```
デジタル庁基準のスキルで開発して。〇〇の機能を追加したい。
```

初回はプロジェクトにテンプレートを配置します（既存ファイルは上書きしません）。

```bash
python ~/.claude/skills/digital-ai-guide/scripts/apply_templates.py <対象リポジトリ>            # macOS / Linux / WSL2
python ~/.claude/skills/digital-ai-guide/scripts/apply_templates.py <対象リポジトリ> --windows  # ネイティブWindows
```

---

## 構成

```
.claude-plugin/              Claude Code プラグイン／マーケットプレイスの定義
skills/digital-ai-guide/
├── SKILL.md                 スキル本体（起動時の確認・絶対ルール・作業手順・完了の定義）
├── references/              ガイドブックの章ごとの要約（必要なときだけ読む）
│   ├── 01_principles.md            定義・4つの基本方針・役割分担・適用範囲
│   ├── 02_information_handling.md  機密性区分と入力可否・承認済みツール・認証情報
│   ├── 03_prompts_by_phase.md      指示の書き方・工程別（企画〜運用）の進め方
│   ├── 04_quality_and_testing.md   品質保証・テスト・品質目標・レビュー9観点・AI-Ready
│   ├── 05_security_and_cicd.md     許可レベル・権限/サンドボックス/フック・MCP 12観点・RAG・CI/CD・SBOM/CBOM
│   ├── 06_logs_artifacts_license.md AI利用ログ・成果物管理・著作権とライセンス
│   ├── 07_checklists.md            A開始前／Bリリース前／Cインシデント／D AI可読／E簡易承認
│   └── 08_governance_outsourcing.md 責任体制・外部委託・インシデント・コスト見積・調達
├── templates/               プロジェクトに置くひな形
│   ├── AGENTS.md / CLAUDE.md / GEMINI.md
│   ├── claude/settings.json            macOS・Linux・WSL2 用（サンドボックスあり）
│   ├── claude/settings.windows.json    ネイティブWindows 用（権限ルール＋フック）
│   ├── claude/managed-settings.json    組織の管理者が配布する最低基準
│   ├── claude/hooks/block-production.sh / .ps1
│   ├── github/workflows/ai-quality-gate.yml  Lint→SAST→シークレット→依存関係→テスト→SBOM
│   ├── github/pull_request_template.md
│   └── docs/ adr-template.md・ai-usage-log.md・ai-usage-inventory.md・handoff-memo.md
└── scripts/apply_templates.py   テンプレートの一括配置（上書きしない）
```

## 注意
- ガイドブックの数値（カバレッジ80%、10ファイル／300行、6か月ごとの再確認 等）は**設定例**です。プロジェクトに合わせて変えてください。
- 設定名・モード名は各ツールの版で変わります。導入時に公式ドキュメントで確認してください（ガイドブック自体も2026年12月時点の仕様に基づくと明記しています）。
- ワークフローの外部アクションは、導入時に**コミットSHAで固定**してください（OWASP CICD-SEC-8）。
- Claude Code のサンドボックスはネイティブWindowsでは使えません。Windowsでは `settings.windows.json`（権限ルール＋フック）を使うか、WSL2・開発コンテナで動かしてください。
