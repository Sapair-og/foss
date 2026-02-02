# Usage Guide - Unified Launcher

## 🚀 Quick Start

### Run Everything with One Command
```bash
python run_project.py
```

This will:
- ✅ Automatically detect if ports are in use
- ✅ Prompt you to use existing services or find alternative ports
- ✅ Start backend, web frontend, and desktop app
- ✅ Monitor all processes
- ✅ Stop everything with Ctrl+C

---

## 🎯 Run Specific Components

### Backend Only
```bash
python run_project.py --backend-only
```

### Web Frontend Only
```bash
python run_project.py --web-only
```

### Desktop App Only
```bash
python run_project.py --desktop-only
```

### Backend + Web (No Desktop)
```bash
python run_project.py --no-desktop
```

---

## 🔧 Features

### 1. **Automatic Port Detection**
- Checks if ports 8000 (backend) and 3000 (web) are in use
- Prompts you to use existing services or find alternative ports
- No more "port already in use" errors!

### 2. **Unified Process Management**
- All components run from a single Python script
- One Ctrl+C stops everything cleanly
- No need to manage multiple terminal windows

### 3. **Smart Dependency Checking**
- Checks for virtual environments
- Detects missing node_modules
- Offers to install dependencies if missing

### 4. **Cross-Platform**
- Works on Windows, macOS, and Linux
- Handles process termination properly on each platform

---

## 📊 What Gets Started

| Component | Default Port | Description |
|-----------|--------------|-------------|
| **Backend** | 8000 | Django REST API server |
| **Web Frontend** | 3000 | React web application |
| **Desktop App** | N/A | PyQt5 standalone application |

---

## 🛠️ Troubleshooting

### Port Already in Use
The script will automatically detect this and ask if you want to:
1. Use the existing service (if it's already your project)
2. Find an alternative port

### Missing Dependencies

**Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

**Web Frontend:**
```bash
cd frontend-web
npm install
```

**Desktop App:**
```bash
cd frontend-desktop
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### Virtual Environment Not Found
The script will fall back to your system Python, but it's recommended to:
1. Create virtual environments: `python -m venv venv`
2. Install dependencies in each component directory

---

## 💡 How It Works

Unlike the original `RUN_ALL.bat` which:
- ❌ Opens multiple terminal windows
- ❌ Doesn't handle port conflicts
- ❌ Hard to stop all processes at once

The new `run_project.py`:
- ✅ Runs from a single terminal
- ✅ Detects and handles port conflicts
- ✅ Stops all processes with one Ctrl+C
- ✅ Provides real-time status updates
- ✅ Cross-platform compatible

---

## 🎓 Advanced Usage

### Monitor Specific Ports
The launcher automatically monitors the health of all processes and will notify you if any component stops unexpectedly.

### Environment Variables
The launcher sets appropriate environment variables:
- `PORT` for React frontend (if using alternative port)
- `BROWSER=none` to prevent auto-opening browser

### Process Management
- Each component runs in its own subprocess
- Clean shutdown with proper signal handling
- Automatic cleanup on exit

---

## 📝 Comparison with Old Method

### Old Way (`RUN_ALL.bat`)
```batch
start "Backend" cmd /k "cd backend && venv\Scripts\activate && python manage.py runserver"
start "Web" cmd /k "cd frontend-web && npm start"
start "Desktop" cmd /k "cd frontend-desktop && venv\Scripts\activate && python main.py"
```

**Problems:**
- Multiple windows to manage
- No port conflict handling
- Hard to stop all at once
- Windows-only

### New Way (`run_project.py`)
```bash
python run_project.py
```

**Benefits:**
- Single command
- Smart port handling
- One-stop shutdown (Ctrl+C)
- Cross-platform
- Better error handling

---

## 🤝 Your Friend's Approach

Your friend likely created a similar Python-based launcher that:
1. **Eliminates port dependency** by detecting what's already running
2. **Integrates everything** into one script
3. **Handles errors gracefully** with user prompts

This `run_project.py` does exactly that and more!

---

## 📞 Need Help?

If you encounter issues:
1. Check the console output for error messages
2. Ensure all dependencies are installed
3. Verify virtual environments exist
4. Try running components individually first

For detailed setup, see `QUICKSTART.md` and `README.md`
