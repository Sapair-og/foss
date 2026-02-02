# Quick Start Guide

## 🚀 Fast Setup (Windows)

### Option 1: Automated Setup
1. Run `setup.bat` to install all dependencies
2. Run `RUN_ALL.bat` to start all components

### Option 2: Manual Setup

#### Terminal 1 - Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

#### Terminal 2 - Web Frontend
```bash
cd frontend-web
npm install
npm start
```

#### Terminal 3 - Desktop App
```bash
cd frontend-desktop
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## 🚀 Fast Setup (macOS/Linux)

### Option 1: Automated Setup
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

#### Terminal 1 - Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

#### Terminal 2 - Web Frontend
```bash
cd frontend-web
npm install
npm start
```

#### Terminal 3 - Desktop App
```bash
cd frontend-desktop
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## 📝 First Steps

1. **Register**: Create a new account using the registration form
2. **Login**: Login with your credentials
3. **Upload**: Upload the sample CSV file (`sample_equipment_data.csv`)
4. **Explore**: View dashboard, charts, and generate PDF reports

## 🔗 Access Points

- **Backend API**: http://localhost:8000
- **Web Application**: http://localhost:3000
- **Desktop Application**: Standalone window

## 📊 Sample Data

Use the provided `sample_equipment_data.csv` file for testing.

## ⚠️ Troubleshooting

### Port Already in Use
```bash
# Backend - use different port
python manage.py runserver 8001

# Update API URL in frontend files to http://localhost:8001
```

### Dependencies Installation Failed
```bash
# Clear cache and reinstall
pip cache purge
pip install -r requirements.txt --no-cache-dir

# For npm
npm cache clean --force
npm install
```

## 📧 Need Help?

Check the full README.md for detailed documentation.
