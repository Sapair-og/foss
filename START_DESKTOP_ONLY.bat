@echo off
REM ========================================
REM Start Desktop App Only
REM (Backend must be running separately)
REM ========================================

echo.
echo ==========================================
echo  Starting Desktop Application Only
echo ==========================================
echo.

python run_project.py --desktop-only --auto

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start desktop app.
    echo Make sure backend is running first!
    echo.
    pause
)
