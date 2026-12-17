#!/bin/bash
# 本番環境への接続を含むシェルコマンドを、AIが実行する前に止めるフック（PreToolUse）。
# 基準：DS-930 2.3.2③。終了コード2で実行を止め、標準エラーの理由をAIに返す。
# ※補助的な対策。主対策は「本番の認証情報をエージェントから見えなくすること」。
# 検出パターンは組織のホスト名・コンテキスト名に合わせて書き換える。

INPUT=$(cat)
if command -v jq >/dev/null 2>&1; then
  COMMAND=$(printf '%s' "$INPUT" | jq -r '.tool_input.command // ""')
else
  # jq が無い環境では入力全体を対象に判定する
  COMMAND="$INPUT"
fi

PATTERN='prod\.|production|--context[= ]?prod|(^|[[:space:]/"'"'"'])\.env(\.[A-Za-z0-9_]+)?($|[[:space:]"'"'"'])|--dangerously-skip-permissions'
if printf '%s' "$COMMAND" | grep -Eqi "$PATTERN"; then
  echo "本番環境への接続・認証情報ファイルの参照・確認省略を含むコマンドは実行できません（DS-930 準拠のフック）。必要なら人間に依頼してください。" >&2
  exit 2
fi
exit 0
