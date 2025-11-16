@echo off
echo 日記アプリの開発サーバーを起動しています...
echo.
echo ブラウザで以下のURLにアクセスしてください:
echo http://127.0.0.1:8000/
echo.
echo サーバーを停止する場合は Ctrl + C を押してください
echo.
cd /d "%~dp0"
python manage.py runserver
pause


