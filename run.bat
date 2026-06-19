@echo off
REM ============================================================
REM  ABCDryBASIN Knowledge Portal - one-click launcher (Windows)
REM  Frees port 8501 (kills any old Streamlit) then starts fresh.
REM  Double-click this file, or run:  run.bat
REM  To use another port, change 8501 in BOTH lines below.
REM ============================================================

set PORT=8501

echo Freeing port %PORT% (stopping any previous app)...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :%PORT% ^| findstr LISTENING') do taskkill /PID %%a /F >nul 2>&1

REM --- If you use the virtual environment, uncomment the next line ---
REM call .venv\Scripts\activate.bat

echo Starting the app on http://localhost:%PORT%  (press Ctrl+C here to stop)
streamlit run Home.py --server.port %PORT%
