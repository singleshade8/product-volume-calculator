@echo off
cd /d "%~dp0"

set PYTHON_EXE=python

echo Installing dependencies...
%PYTHON_EXE% -m pip install -r requirements.txt

start http://localhost:8502
%PYTHON_EXE% -m streamlit run app.py --server.port 8502

pause
