# 本番環境への接続を含むコマンドを、AIが実行する前に止めるフック（PreToolUse・ネイティブWindows用）。
# 基準：DS-930 2.3.2③。終了コード2で実行を止め、標準エラーの理由をAIに返す。
# ※補助的な対策。主対策は「本番の認証情報をエージェントから見えなくすること」。
# 検出パターンは組織のホスト名・コンテキスト名に合わせて書き換える。

$raw = [Console]::In.ReadToEnd()
$command = $raw
try {
    $data = $raw | ConvertFrom-Json
    if ($null -ne $data.tool_input -and $null -ne $data.tool_input.command) {
        $command = [string]$data.tool_input.command
    }
} catch {
    # JSONとして読めない場合は入力全体で判定する
}

$pattern = 'prod\.|production|--context[= ]?prod|(^|[\s/"''])\.env(\.\w+)?($|[\s"''])|--dangerously-skip-permissions'
if ($command -match $pattern) {
    [Console]::Error.WriteLine("本番環境への接続・認証情報ファイルの参照・確認省略を含むコマンドは実行できません（DS-930 準拠のフック）。必要なら人間に依頼してください。")
    exit 2
}
exit 0
