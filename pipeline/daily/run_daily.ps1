# Chạy bổ sung dataset hằng ngày (Task Scheduler gọi file này). Log: <Work>\log-<ngày>.txt
param(
  [string]$Root = "D:\webapp-ui-design",
  [string]$Repo = "D:\webapp-ui-design\webapp-ui-design",
  [string]$Extra = ""
)
$Py   = Join-Path $Root ".venv-capture\Scripts\python.exe"
$Work = Join-Path $Root "dataset-capture\daily"
$Base = Join-Path $Root "dataset-capture\v6\comp-out"
New-Item -ItemType Directory -Force $Work | Out-Null
$Log = Join-Path $Work ("log-" + (Get-Date -Format "yyyy-MM-dd") + ".txt")
$env:PYTHONIOENCODING = "utf-8"
$env:PATH = (Join-Path $Root ".venv-capture\Scripts") + ";" + $env:PATH
Set-Location $Repo
"=== bắt đầu $(Get-Date -Format s)" | Out-File -Append -Encoding utf8 $Log
git checkout main *>> $Log
git pull --ff-only origin main *>> $Log
$args2 = @("pipeline\daily\daily_update.py", "--work", $Work, "--base", $Base, "--push", "--publish")
if ($Extra) { $args2 += $Extra.Split(" ") }
& $Py @args2 *>> $Log
"=== kết thúc $(Get-Date -Format s) mã $LASTEXITCODE" | Out-File -Append -Encoding utf8 $Log
exit $LASTEXITCODE
