# Chemical Equipment Parameter Visualizer

A hybrid web and desktop application for visualizing and analyzing chemical equipment parameters. This project demonstrates full-stack development with Django backend, React web frontend, and PyQt5 desktop application.

## 🎯 Project Overview

This application allows users to:
- Upload CSV files containing chemical equipment data
- View comprehensive analytics and visualizations
- Generate PDF reports
- Manage dataset history (last 5 uploads)
- Access data through both web and desktop interfaces

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Django + Django REST Framework | RESTful API server |
| **Web Frontend** | React.js + Chart.js | Interactive web interface |
| **Desktop Frontend** | PyQt5 + Matplotlib | Standalone desktop application |
| **Data Processing** | Pandas | CSV parsing and analytics |
| **Database** | SQLite | Data persistence |
| **Authentication** | Token-based Auth | User management |
| **Reports** | ReportLab | PDF generation |

## 📋 Features

### Core Features
- ✅ **CSV Upload** - Upload chemical equipment data via web or desktop
- ✅ **Data Visualization** - Interactive charts (Pie, Bar) for equipment analysis
- ✅ **Summary Statistics** - Automatic calculation of averages and distributions
- ✅ **History Management** - Store and manage last 5 datasets
- ✅ **PDF Reports** - Generate downloadable PDF reports
- ✅ **Authentication** - User registration and login system
- ✅ **Responsive UI** - Beautiful, modern interface on both platforms

### Analytics Provided
- Total equipment count
- Equipment type distribution
- Average flowrate, pressure, and temperature
- Equipment-wise detailed data tables

## 📁 Project Structure

```
chemical-equipment-visualizer/
├── backend/                      # Django Backend
│   ├── chemical_backend/         # Main project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── api/                      # API application
│   │   ├── models.py            # Database models
│   │   ├── serializers.py       # DRF serializers
│   │   ├── views.py             # API endpoints
│   │   ├── urls.py              # API routes
│   │   ├── utils.py             # PDF generation
│   │   └── admin.py             # Admin interface
│   ├── manage.py
│   └── requirements.txt
│
├── frontend-web/                 # React Web Frontend
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/          # Reusable components
│   │   │   └── Navbar.js
│   │   ├── pages/               # Page components
│   │   │   ├── Dashboard.js
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   ├── Upload.js
│   │   │   ├── History.js
│   │   │   └── DatasetDetail.js
│   │   ├── services/            # API integration
│   │   │   └── api.js
│   │   ├── styles/              # CSS files
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
│
├── frontend-desktop/             # PyQt5 Desktop Application
│   ├── gui/                     # GUI components
│   │   ├── main_window.py
│   │   ├── login_dialog.py
│   │   ├── dashboard.py
│   │   ├── upload_widget.py
│   │   ├── history_widget.py
│   │   └── dataset_detail.py
│   ├── utils/                   # Utilities
│   │   └── api_client.py
│   ├── main.py                  # Application entry point
│   └── requirements.txt
│
└── sample_equipment_data.csv    # Sample data file
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn
- Git

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd chemical-equipment-visualizer
```

### 2. Backend Setup (Django)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional, for admin access)
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

The backend will be available at `http://localhost:8000`

### 3. Web Frontend Setup (React)

Open a new terminal:

```bash
# Navigate to web frontend directory
cd frontend-web

# Install dependencies
npm install

# Start the development server
npm start
```

The web application will open at `http://localhost:3000`

### 4. Desktop Application Setup (PyQt5)

Open a new terminal:

```bash
# Navigate to desktop frontend directory
cd frontend-desktop

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the desktop application
python main.py
```

## 📊 Sample Data Format

Your CSV file should have the following columns:

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Reactor-A1,Reactor,150.5,25.3,350.0
Pump-B2,Pump,200.0,45.0,80.5
Heat Exchanger-C3,Heat Exchanger,180.0,30.5,250.0
```

A sample file `sample_equipment_data.csv` is provided in the root directory.

## 🔑 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/logout/` - Logout user

### Datasets
- `GET /api/datasets/` - List all datasets (last 5)
- `GET /api/datasets/{id}/` - Get dataset details
- `GET /api/datasets/{id}/summary/` - Get dataset summary
- `GET /api/datasets/{id}/download_pdf/` - Download PDF report
- `DELETE /api/datasets/{id}/` - Delete dataset

### Upload
- `POST /api/upload/` - Upload CSV file

### Statistics
- `GET /api/statistics/` - Get overall statistics

## 💻 Usage Guide

### Web Application

1. **Register/Login**: Create an account or login
2. **Upload Data**: Navigate to "Upload Data" and select your CSV file
3. **View Dashboard**: See overall statistics and visualizations
4. **Explore Datasets**: Click on any dataset to view detailed information
5. **Download Reports**: Generate and download PDF reports
6. **Manage History**: View and delete old datasets

### Desktop Application

1. **Login**: Enter your credentials in the login dialog
2. **Dashboard**: View overall statistics with charts
3. **Upload**: Use drag-and-drop or browse to upload CSV files
4. **History**: Browse all uploaded datasets
5. **Details**: Click any dataset to view comprehensive details
6. **PDF Export**: Download professional PDF reports

## 🎨 Features Showcase

### Dashboard
- Real-time statistics cards
- Interactive pie charts for equipment type distribution
- Bar charts for average parameters
- Recent datasets quick access

### Data Visualization
- **Pie Chart**: Equipment type distribution
- **Bar Chart**: Average flowrate, pressure, and temperature
- **Data Tables**: Sortable, detailed equipment listings

### PDF Reports
- Professional formatting
- Summary statistics
- Equipment type distribution
- Sample data table
- Timestamp and metadata

## 🔒 Security Features

- Token-based authentication
- Password hashing
- CORS configuration
- User-specific data isolation
- Secure file upload validation

## 🧪 Testing

### Backend Testing
```bash
cd backend
python manage.py test
```

### Web Frontend Testing
```bash
cd frontend-web
npm test
```

### Manual Testing Checklist
- [ ] User registration and login
- [ ] CSV file upload
- [ ] Data visualization rendering
- [ ] PDF report generation
- [ ] Dataset deletion
- [ ] Multi-user support
- [ ] Error handling

## 📦 Deployment

### Backend Deployment (Example: Heroku)

```bash
# Install Heroku CLI
# Create Procfile
web: gunicorn chemical_backend.wsgi

# Add to requirements.txt
gunicorn==21.2.0

# Deploy
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
```

### Frontend Deployment (Example: Vercel)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd frontend-web
vercel --prod
```

## 🐛 Troubleshooting

### Backend Issues
- **Port 8000 already in use**: Change port with `python manage.py runserver 8001`
- **Database errors**: Delete `db.sqlite3` and run migrations again
- **Module not found**: Ensure virtual environment is activated

### Frontend Issues
- **npm install fails**: Try deleting `node_modules` and `package-lock.json`, then reinstall
- **API connection error**: Verify backend is running on port 8000
- **CORS errors**: Check CORS settings in Django settings.py

### Desktop App Issues
- **PyQt5 import error**: Reinstall with `pip install PyQt5 --force-reinstall`
- **Matplotlib not displaying**: Check backend with `import matplotlib; matplotlib.use('Qt5Agg')`

## 👥 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Created as part of the Intern Screening Task - Hybrid Web + Desktop Application

## 🙏 Acknowledgments

- Django REST Framework documentation
- React.js community
- PyQt5 tutorials
- Chart.js and Matplotlib libraries
- Sample chemical equipment data

## 📧 Support

For issues and questions, please open an issue on GitHub or contact the development team.

---

**Note**: This is a demonstration project. For production use, implement additional security measures, comprehensive testing, and proper deployment configurations.
