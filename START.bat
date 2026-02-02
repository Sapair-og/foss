@echo off
REM ========================================
REM Chemical Equipment Visualizer - Easy Launcher
REM ========================================

echo.
echo ==========================================
echo  Chemical Equipment Visualizer
echo  Quick Start Launcher
echo ==========================================
echo.

REM Check if run_project.py exists
if not exist "run_project.py" (
    echo ERROR: run_project.py not found!
    echo Please ensure you're in the correct directory.
    pause
    exit /b 1
)

REM Run the Python launcher in auto mode
echo Starting application in auto mode...
echo.
python run_project.py --auto

REM If Python command fails
if errorlevel 1 (
    echo.
    echo ERROR: Failed to start. Make sure Python is installed.
    echo.
    pause
)
