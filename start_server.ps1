# PowerShell起動スクリプト
Write-Host "日記アプリの開発サーバーを起動しています..." -ForegroundColor Green
Write-Host ""
Write-Host "ブラウザで以下のURLにアクセスしてください:" -ForegroundColor Yellow
Write-Host "http://127.0.0.1:8000/" -ForegroundColor Cyan
Write-Host ""
Write-Host "サーバーを停止する場合は Ctrl + C を押してください" -ForegroundColor Yellow
Write-Host ""

Set-Location $PSScriptRoot
python manage.py runserver







