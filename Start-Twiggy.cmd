@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" py -3.12 -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
if not exist twiggy_genie_v1\dishes.json .venv\Scripts\python.exe seed.py
if errorlevel 1 goto fail
.venv\Scripts\python.exe launch.py
:fail
pause
