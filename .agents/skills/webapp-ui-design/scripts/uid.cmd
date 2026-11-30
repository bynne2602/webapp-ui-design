@echo off
rem Wrapper Windows cho engine ui_intel. Ưu tiên UID_HOME; nếu chưa đặt thì thử các thư mục cha.
setlocal
if not "%UID_HOME%"=="" goto run
if exist "%~dp0.uid-home" (set /p UID_HOME=<"%~dp0.uid-home" & goto run)
for %%D in ("%~dp0..\.." "%~dp0..\..\.." "%~dp0..\..\..\..") do (
  if exist "%%~D\taxonomy\kinds.yaml" (set "UID_HOME=%%~fD" & goto run)
)
echo uid: khong tim thay UID_HOME. Dat bien UID_HOME=duong\dan\webapp-ui-design 1>&2
exit /b 2
:run
set "PYTHONPATH=%UID_HOME%\engine;%PYTHONPATH%"
set "PY=python"
if exist "%~dp0.uid-python" set /p PY=<"%~dp0.uid-python"
"%PY%" -m ui_intel %*
