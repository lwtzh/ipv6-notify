@echo off
chcp 65001 >nul
cd /d "%~dp0.."
echo Building IPv6-Notify...

pip show pyinstaller >nul 2>&1
if %errorlevel% neq 0 (
    pip install pyinstaller
)

pyinstaller ^
    --onefile ^
    --windowed ^
    --name ipv6-notify ^
    --add-data "config.yaml.example;." ^
    --hidden-import yaml ^
    --clean ^
    ipv6_notify\__main__.py

echo Build completed!
echo Output: dist\ipv6-notify.exe
pause
