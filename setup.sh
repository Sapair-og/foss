#!/bin/bash

echo "=========================================="
echo "Chemical Equipment Visualizer Setup"
echo "=========================================="
echo ""

# Backend Setup
echo "Setting up Backend..."
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

echo "Backend setup complete!"
echo ""

# Deactivate venv for backend
deactivate

# Return to root
cd ..

# Frontend Web Setup
echo "Setting up Web Frontend..."
cd frontend-web

# Install dependencies
npm install

echo "Web Frontend setup complete!"
echo ""

# Return to root
cd ..

# Frontend Desktop Setup
echo "Setting up Desktop Application..."
cd frontend-desktop

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo "Desktop Application setup complete!"
echo ""

# Deactivate venv
deactivate

# Return to root
cd ..

echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "To start the application:"
echo ""
echo "1. Backend:"
echo "   cd backend"
echo "   source venv/bin/activate  # On Windows: venv\\Scripts\\activate"
echo "   python manage.py runserver"
echo ""
echo "2. Web Frontend:"
echo "   cd frontend-web"
echo "   npm start"
echo ""
echo "3. Desktop App:"
echo "   cd frontend-desktop"
echo "   source venv/bin/activate  # On Windows: venv\\Scripts\\activate"
echo "   python main.py"
echo ""
