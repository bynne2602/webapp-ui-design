# Cài một lần: thư viện cho venv chụp + đăng ký lịch chạy 5:00 sáng mỗi ngày.
param(
  [string]$Root = "D:\webapp-ui-design",
  [string]$Repo = "D:\webapp-ui-design\webapp-ui-design",
  [string]$At = "5:00am"
)
$Py = Join-Path $Root ".venv-capture\Scripts\python.exe"
if (-not (Test-Path $Py)) { python -m venv (Join-Path $Root ".venv-capture") }
& $Py -m pip install --upgrade pip
& $Py -m pip install -e "$Repo[dev]" playwright pillow build twine
& $Py -m playwright install chromium

$ps = "-NoProfile -ExecutionPolicy Bypass -File `"$Repo\pipeline\daily\run_daily.ps1`" -Root `"$Root`" -Repo `"$Repo`""
$action   = New-ScheduledTaskAction -Execute "powershell.exe" -Argument $ps -WorkingDirectory $Repo
$trigger  = New-ScheduledTaskTrigger -Daily -At $At
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
            -ExecutionTimeLimit (New-TimeSpan -Hours 8) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "webapp-ui-design-daily-dataset" -Action $action -Trigger $trigger -Settings $settings `
  -Description "Bổ sung dataset component từ site thật, ra bản, push GitHub, đăng PyPI/npm" -Force
Get-ScheduledTask -TaskName "webapp-ui-design-daily-dataset" | Format-List TaskName, State
