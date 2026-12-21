@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto dependencies
echo Preparando el entorno local de Sonic Desktop...
where py >nul 2>nul
if errorlevel 1 (
    python -m venv .venv
) else (
    py -3 -m venv .venv
)
if errorlevel 1 goto failed
:dependencies
".venv\Scripts\python.exe" -c "import PySide6.QtWidgets, PySide6.QtTest; assert PySide6.__version__ == '6.12.1'" >nul 2>nul
if not errorlevel 1 goto run
echo Instalando PySide6 en .venv ...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
:run
start "" ".venv\Scripts\pythonw.exe" "%CD%\main.py"
exit /b 0
:failed
echo No se pudo preparar el proyecto. Comprueba Python 3.12 de 64 bits y la conexion a Internet.
pause
exit /b 1
