@echo off
cd /d "%~dp0"
git add .
git commit -m "Cap nhat bo nao va tien do du an"
git push origin main
pause
