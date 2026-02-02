@echo off
echo ==========================================
echo Starting Chemical Equipment Visualizer
echo ==========================================
echo.
echo Starting all components...
echo.

REM Start Backend in new window
echo Starting Backend Server...
start "Backend Server" cmd /k "cd backend && venv\Scripts\activate && python manage.py runserver"

REM Wait a bit for backend to start
timeout /t 5 /nobreak

REM Start Web Frontend in new window
echo Starting Web Frontend...
start "Web Frontend" cmd /k "cd frontend-web && npm start"

REM Start Desktop App in new window
echo Starting Desktop Application...
start "Desktop App" cmd /k "cd frontend-desktop && venv\Scripts\activate && python main.py"

echo.
echo All components started!
echo Close the terminal windows to stop the services.
echo.
pause
