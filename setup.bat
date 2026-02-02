@echo off
echo ==========================================
echo Chemical Equipment Visualizer Setup
echo ==========================================
echo.

REM Backend Setup
echo Setting up Backend...
cd backend

REM Create virtual environment
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate

REM Install dependencies
pip install -r requirements.txt

REM Run migrations
python manage.py makemigrations
python manage.py migrate

echo Backend setup complete!
echo.

REM Deactivate venv
call venv\Scripts\deactivate

REM Return to root
cd ..

REM Frontend Web Setup
echo Setting up Web Frontend...
cd frontend-web

REM Install dependencies
call npm install

echo Web Frontend setup complete!
echo.

REM Return to root
cd ..

REM Frontend Desktop Setup
echo Setting up Desktop Application...
cd frontend-desktop

REM Create virtual environment
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate

REM Install dependencies
pip install -r requirements.txt

echo Desktop Application setup complete!
echo.

REM Deactivate venv
call venv\Scripts\deactivate

REM Return to root
cd ..

echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo To start the application:
echo.
echo 1. Backend:
echo    cd backend
echo    venv\Scripts\activate
echo    python manage.py runserver
echo.
echo 2. Web Frontend:
echo    cd frontend-web
echo    npm start
echo.
echo 3. Desktop App:
echo    cd frontend-desktop
echo    venv\Scripts\activate
echo    python main.py
echo.
pause
