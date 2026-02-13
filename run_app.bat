@echo off
REM Change this path if your Python is in a different location
set PYTHON_EXE=python

REM Go to this BAT file's directory
cd /d "%~dp0"

REM Start Streamlit app on a fixed port
%PYTHON_EXE% -m streamlit run app.py --server.port 8502

pause
