#!/usr/bin/env python
"""
Unified launcher for Chemical Equipment Visualizer
This script runs all components (backend, frontend-web, frontend-desktop) 
without relying on separate ports or multiple terminal windows.
"""

import subprocess
import sys
import os
import time
import signal
import socket
from pathlib import Path

class ProjectLauncher:
    def __init__(self, auto_mode=False):
        self.processes = []
        self.base_dir = Path(__file__).parent
        self.backend_dir = self.base_dir / "backend"
        self.frontend_web_dir = self.base_dir / "frontend-web"
        self.frontend_desktop_dir = self.base_dir / "frontend-desktop"
        self.auto_mode = auto_mode  # Auto-accept defaults if True
        
    def is_port_in_use(self, port):
        """Check if a port is already in use"""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(('localhost', port))
                return False
            except OSError:
                return True
    
    def find_available_port(self, start_port):
        """Find an available port starting from start_port"""
        port = start_port
        while self.is_port_in_use(port):
            port += 1
            if port > start_port + 100:  # Limit search
                raise Exception(f"No available port found near {start_port}")
        return port
    
    def start_backend(self, port=8000):
        """Start Django backend server"""
        print(f"\n{'='*60}")
        print(f"🚀 Starting Backend Server on port {port}...")
        print(f"{'='*60}")
        
        # Check if port is in use
        if self.is_port_in_use(port):
            print(f"⚠️  Port {port} is already in use!")
            if self.auto_mode:
                print(f"✅ Auto mode: Using existing backend on port {port}")
                return port
            else:
                try:
                    use_existing = input(f"Use existing backend on port {port}? (y/n): ").lower()
                    if use_existing == 'y':
                        print(f"✅ Using existing backend on port {port}")
                        return port
                    else:
                        port = self.find_available_port(port + 1)
                        print(f"📍 Using alternative port: {port}")
                except (EOFError, KeyboardInterrupt):
                    print(f"\n✅ Auto-accepting: Using existing backend on port {port}")
                    return port
        
        # Activate venv and start server
        python_exe = self.backend_dir / "venv" / "Scripts" / "python.exe"
        if not python_exe.exists():
            python_exe = sys.executable  # Fallback to current Python
        
        manage_py = self.backend_dir / "manage.py"
        
        try:
            process = subprocess.Popen(
                [str(python_exe), str(manage_py), "runserver", str(port)],
                cwd=str(self.backend_dir),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if sys.platform == 'win32' else 0
            )
            self.processes.append(('Backend', process))
            
            # Wait for server to start
            print("⏳ Waiting for backend to start...")
            time.sleep(3)
            
            if process.poll() is None:
                print(f"✅ Backend started successfully on http://localhost:{port}")
                return port
            else:
                print("❌ Backend failed to start")
                return None
                
        except Exception as e:
            print(f"❌ Error starting backend: {e}")
            return None
    
    def start_frontend_web(self, port=3000):
        """Start React web frontend"""
        print(f"\n{'='*60}")
        print(f"🌐 Starting Web Frontend on port {port}...")
        print(f"{'='*60}")
        
        # Check if port is in use
        if self.is_port_in_use(port):
            print(f"⚠️  Port {port} is already in use!")
            if self.auto_mode:
                print(f"✅ Auto mode: Using existing web frontend on port {port}")
                return port
            else:
                try:
                    use_existing = input(f"Use existing web frontend on port {port}? (y/n): ").lower()
                    if use_existing == 'y':
                        print(f"✅ Using existing web frontend on port {port}")
                        return port
                    else:
                        port = self.find_available_port(port + 1)
                        print(f"📍 Using alternative port: {port}")
                except (EOFError, KeyboardInterrupt):
                    print(f"\n✅ Auto-accepting: Using existing web frontend on port {port}")
                    return port
        
        # Check if node_modules exists
        node_modules = self.frontend_web_dir / "node_modules"
        if not node_modules.exists():
            print("⚠️  node_modules not found. Run 'npm install' first!")
            if self.auto_mode:
                print("⚠️  Auto mode: Skipping web frontend (node_modules missing)")
                return None
            else:
                try:
                    install = input("Install dependencies now? (y/n): ").lower()
                    if install == 'y':
                        print("📦 Installing npm packages...")
                        subprocess.run(['npm', 'install'], cwd=str(self.frontend_web_dir), check=True)
                    else:
                        return None
                except (EOFError, KeyboardInterrupt):
                    print("\n⚠️  Skipping web frontend installation")
                    return None
        
        try:
            # Set PORT environment variable for React
            env = os.environ.copy()
            env['PORT'] = str(port)
            env['BROWSER'] = 'none'  # Don't auto-open browser
            
            process = subprocess.Popen(
                ['npm', 'start'],
                cwd=str(self.frontend_web_dir),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                env=env,
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if sys.platform == 'win32' else 0
            )
            self.processes.append(('Web Frontend', process))
            
            print("⏳ Waiting for web frontend to start...")
            time.sleep(5)
            
            if process.poll() is None:
                print(f"✅ Web frontend started successfully on http://localhost:{port}")
                return port
            else:
                print("❌ Web frontend failed to start")
                return None
                
        except Exception as e:
            print(f"❌ Error starting web frontend: {e}")
            return None
    
    def start_desktop_app(self):
        """Start PyQt5 desktop application"""
        print(f"\n{'='*60}")
        print(f"🖥️  Starting Desktop Application...")
        print(f"{'='*60}")
        
        python_exe = self.frontend_desktop_dir / "venv" / "Scripts" / "python.exe"
        if not python_exe.exists():
            python_exe = sys.executable
        
        main_py = self.frontend_desktop_dir / "main.py"
        
        try:
            process = subprocess.Popen(
                [str(python_exe), str(main_py)],
                cwd=str(self.frontend_desktop_dir),
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if sys.platform == 'win32' else 0
            )
            self.processes.append(('Desktop App', process))
            
            time.sleep(2)
            
            if process.poll() is None:
                print("✅ Desktop application started successfully")
                return True
            else:
                print("❌ Desktop application failed to start")
                return False
                
        except Exception as e:
            print(f"❌ Error starting desktop app: {e}")
            return False
    
    def monitor_processes(self):
        """Monitor running processes"""
        print(f"\n{'='*60}")
        print("📊 All components are running!")
        print(f"{'='*60}")
        print("\nPress Ctrl+C to stop all services...\n")
        
        try:
            while True:
                time.sleep(1)
                # Check if any process has died
                for name, process in self.processes:
                    if process.poll() is not None:
                        print(f"\n⚠️  {name} has stopped!")
        except KeyboardInterrupt:
            print("\n\n🛑 Shutting down all services...")
            self.cleanup()
    
    def cleanup(self):
        """Stop all running processes"""
        for name, process in self.processes:
            try:
                print(f"Stopping {name}...")
                if sys.platform == 'win32':
                    subprocess.run(['taskkill', '/F', '/T', '/PID', str(process.pid)], 
                                   stderr=subprocess.DEVNULL)
                else:
                    process.send_signal(signal.SIGTERM)
                process.wait(timeout=5)
            except Exception as e:
                print(f"Error stopping {name}: {e}")
        
        print("\n✅ All services stopped. Goodbye!")
    
    def run(self, start_backend=True, start_web=True, start_desktop=True):
        """Run all selected components"""
        print(f"\n{'='*60}")
        print("Chemical Equipment Visualizer - Unified Launcher")
        print(f"{'='*60}\n")
        
        backend_port = None
        web_port = None
        
        if start_backend:
            backend_port = self.start_backend()
            if backend_port is None:
                print("\n❌ Failed to start backend. Exiting...")
                return
        
        if start_web:
            web_port = self.start_frontend_web()
            # Web frontend is optional
        
        if start_desktop:
            self.start_desktop_app()
        
        # Show access information
        print(f"\n{'='*60}")
        print("🔗 Access Points:")
        print(f"{'='*60}")
        if backend_port:
            print(f"Backend API: http://localhost:{backend_port}")
        if web_port:
            print(f"Web App: http://localhost:{web_port}")
        print(f"Desktop App: Running in separate window")
        print(f"{'='*60}\n")
        
        # Monitor processes
        self.monitor_processes()

def main():
    """Main entry point"""
    # Check for auto mode
    auto_mode = '--auto' in sys.argv or '-y' in sys.argv
    launcher = ProjectLauncher(auto_mode=auto_mode)
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        if '--backend-only' in sys.argv:
            launcher.run(start_backend=True, start_web=False, start_desktop=False)
        elif '--web-only' in sys.argv:
            launcher.run(start_backend=False, start_web=True, start_desktop=False)
        elif '--desktop-only' in sys.argv:
            launcher.run(start_backend=False, start_web=False, start_desktop=True)
        elif '--no-desktop' in sys.argv:
            launcher.run(start_backend=True, start_web=True, start_desktop=False)
        elif '--help' in sys.argv:
            print("""
Usage: python run_project.py [options]

Options:
    --backend-only    Start only the backend server
    --web-only        Start only the web frontend
    --desktop-only    Start only the desktop application
    --no-desktop      Start backend and web, skip desktop
    --auto, -y        Auto mode: use existing services without prompts
    --help            Show this help message

No arguments: Start all components (backend, web, desktop)

Examples:
    python run_project.py                    # Start everything (interactive)
    python run_project.py --auto             # Start everything (auto-accept defaults)
    python run_project.py --backend-only -y  # Start backend only, auto mode
            """)
        else:
            launcher.run()
    else:
        launcher.run()

if __name__ == '__main__':
    main()
