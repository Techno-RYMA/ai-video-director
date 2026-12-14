@echo off
setlocal
pushd "%~dp0" || exit /b 1
echo Video Generate Pro - local media setup / Yerel video kurulumu
echo For prompts only, open index.html. Sadece prompt icin index.html yeterli.
if exist ".venv\Scripts\python.exe" goto check
py -3 -c "import sys;sys.exit(sys.version_info < (3,10))" >nul 2>&1
if not errorlevel 1 (
 set "PY=py -3"
 goto env
)
python -c "import sys;sys.exit(sys.version_info < (3,10))" >nul 2>&1
if not errorlevel 1 (
 set "PY=python"
 goto env
)
echo Python 3.10+ required: https://www.python.org/downloads/
call :offer Python.Python.3.12
goto stop
:env
choice /C YN /M "Create local .venv? Yerel .venv olusturulsun mu"
if errorlevel 2 goto stop
%PY% -m venv .venv || goto stop
:check
set "EXE=.venv\Scripts\python.exe"
"%EXE%" -c "import doctor,sys;sys.exit(not doctor.python_ok())" || goto badenv
"%EXE%" -c "import doctor,sys;sys.exit(not doctor.pillow_ok())"
if errorlevel 1 (
 choice /C YN /M "Install Pillow in .venv? Pillow kurulsun mu"
 if errorlevel 2 goto stop
 "%EXE%" -m pip install -r requirements.txt || goto stop
)
"%EXE%" -c "import doctor,sys;sys.exit(not doctor.pillow_ok())" || goto stop
"%EXE%" doctor.py
if errorlevel 1 (
 call :offer Gyan.FFmpeg
 goto stop
)
echo READY / HAZIR: .venv\Scripts\python.exe vgp.py
echo Blender optional / 3D icin: https://www.blender.org/download/
popd
pause
exit /b 0
:offer
where winget >nul 2>&1 || exit /b 1
choice /C YN /M "Review and install %1 with WinGet? Paket bilgisi ve kurulum"
if errorlevel 2 exit /b 1
winget show --id %1 -e --source winget || exit /b 1
choice /C YN /M "Confirm install / Kurulumu onayla"
if errorlevel 2 exit /b 1
winget install --id %1 -e --source winget
exit /b
:badenv
echo Existing .venv needs Python 3.10+ / Mevcut .venv kontrol edilmeli.
:stop
echo See START.md. After installation reopen setup.cmd / Kurulumdan sonra setup.cmd dosyasini tekrar ac.
popd
pause
exit /b 1
