@echo off
setlocal
cd /d "%~dp0"
py -3 -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>&1
if not errorlevel 1 (
    set "PORTAL_PY=py -3"
) else (
    python -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>&1
    if errorlevel 1 (
        echo Install Python 3.10 or newer and run this launcher again.
        pause
        exit /b 1
    )
    set "PORTAL_PY=python"
)
start "Facade Lighting Designer" cmd /k %PORTAL_PY% designer.py
start "Three-slot LAN Test" cmd /k %PORTAL_PY% three_slot_player.py
