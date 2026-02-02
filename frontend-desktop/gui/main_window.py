from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                               QStackedWidget, QPushButton, QLabel, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QIcon
from .login_dialog import LoginDialog
from .dashboard import Dashboard
from .upload_widget import UploadWidget
from .history_widget import HistoryWidget
from .dataset_detail import DatasetDetail
from utils.api_client import APIClient
from utils.theme_manager import ThemeManager

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.api_client = APIClient()
        self.current_user = None
        self.theme_manager = ThemeManager()
        self.init_ui()
        self.apply_theme()
        self.show_login()
    
    def init_ui(self):
        """Initialize the UI"""
        self.setWindowTitle('Chemical Equipment Visualizer')
        self.setGeometry(100, 100, 1400, 900)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Top navigation bar
        self.create_navbar()
        main_layout.addWidget(self.navbar)
        
        # Content area with stacked widget
        self.stacked_widget = QStackedWidget()
        main_layout.addWidget(self.stacked_widget)
        
        # Create pages
        self.dashboard = Dashboard(self.api_client)
        self.upload_widget = UploadWidget(self.api_client)
        self.history_widget = HistoryWidget(self.api_client)
        self.dataset_detail = DatasetDetail(self.api_client)
        
        # Add pages to stacked widget
        self.stacked_widget.addWidget(self.dashboard)
        self.stacked_widget.addWidget(self.upload_widget)
        self.stacked_widget.addWidget(self.history_widget)
        self.stacked_widget.addWidget(self.dataset_detail)
        
        # Connect signals
        self.upload_widget.upload_success.connect(self.on_upload_success)
        self.history_widget.dataset_selected.connect(self.show_dataset_detail)
        self.dashboard.dataset_selected.connect(self.show_dataset_detail)
        self.dataset_detail.back_clicked.connect(self.show_history)
        
        # Initially hide navbar
        self.navbar.setVisible(False)
    
    def create_navbar(self):
        """Create navigation bar"""
        self.navbar = QWidget()
        self.navbar.setStyleSheet("""
            QWidget {
                background-color: white;
                border-bottom: 2px solid #e0e0e0;
            }
            QPushButton {
                background-color: transparent;
                border: none;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: bold;
                color: #333;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
                border-radius: 8px;
            }
            QPushButton:pressed {
                background-color: #e0e0e0;
            }
        """)
        
        navbar_layout = QHBoxLayout(self.navbar)
        navbar_layout.setContentsMargins(20, 10, 20, 10)
        
        # Logo
        logo_label = QLabel('⚗️ Chemical Equipment Visualizer')
        logo_font = QFont()
        logo_font.setPointSize(16)
        logo_font.setBold(True)
        logo_label.setFont(logo_font)
        logo_label.setStyleSheet('color: #667eea;')
        navbar_layout.addWidget(logo_label)
        
        navbar_layout.addStretch()
        
        # Navigation buttons
        self.btn_dashboard = QPushButton('Dashboard')
        self.btn_dashboard.clicked.connect(self.show_dashboard)
        navbar_layout.addWidget(self.btn_dashboard)
        
        self.btn_upload = QPushButton('Upload Data')
        self.btn_upload.clicked.connect(lambda: self.stacked_widget.setCurrentWidget(self.upload_widget))
        navbar_layout.addWidget(self.btn_upload)
        
        self.btn_history = QPushButton('History')
        self.btn_history.clicked.connect(self.show_history)
        navbar_layout.addWidget(self.btn_history)
        
        # User info
        self.user_label = QLabel()
        self.user_label.setStyleSheet('color: #666; padding: 0 10px;')
        navbar_layout.addWidget(self.user_label)
        
        # Theme toggle button
        self.btn_theme = QPushButton('🌙')
        self.btn_theme.setToolTip('Toggle Dark Mode')
        self.btn_theme.setFixedSize(40, 40)
        self.btn_theme.setCursor(Qt.PointingHandCursor)
        self.btn_theme.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: 2px solid #667eea;
                border-radius: 20px;
                font-size: 18px;
            }
            QPushButton:hover {
                background-color: #667eea;
            }
        """)
        self.btn_theme.clicked.connect(self.toggle_theme)
        navbar_layout.addWidget(self.btn_theme)
        
        # Logout button
        btn_logout = QPushButton('Logout')
        btn_logout.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border-radius: 8px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        btn_logout.clicked.connect(self.logout)
        navbar_layout.addWidget(btn_logout)
    
    def show_login(self):
        """Show login dialog"""
        login_dialog = LoginDialog(self.api_client, self)
        if login_dialog.exec_():
            self.current_user = login_dialog.user_data
            self.user_label.setText(f"👤 {self.current_user['username']}")
            self.navbar.setVisible(True)
            self.stacked_widget.setCurrentWidget(self.dashboard)
            self.dashboard.refresh()
        else:
            self.close()
    
    def logout(self):
        """Logout user"""
        reply = QMessageBox.question(
            self, 'Logout',
            'Are you sure you want to logout?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.api_client.logout()
            self.current_user = None
            self.navbar.setVisible(False)
            self.show_login()
    
    def on_upload_success(self, dataset_id):
        """Handle successful upload"""
        self.show_dataset_detail(dataset_id)
    
    def show_dataset_detail(self, dataset_id):
        """Show dataset detail page"""
        self.dataset_detail.load_dataset(dataset_id)
        self.stacked_widget.setCurrentWidget(self.dataset_detail)
    
    def show_dashboard(self):
        """Show dashboard page"""
        self.stacked_widget.setCurrentWidget(self.dashboard)
        self.dashboard.refresh()
    
    def show_history(self):
        """Show history page"""
        self.history_widget.refresh()
        self.stacked_widget.setCurrentWidget(self.history_widget)
    
    def toggle_theme(self):
        """Toggle between light and dark theme"""
        current_theme = self.theme_manager.toggle_theme()
        self.apply_theme()
        
        # Update theme toggle button
        if current_theme == 'dark':
            self.btn_theme.setText('☀️')
            self.btn_theme.setToolTip('Toggle Light Mode')
        else:
            self.btn_theme.setText('🌙')
            self.btn_theme.setToolTip('Toggle Dark Mode')
        
        # Refresh all widgets to apply theme
        self.dashboard.refresh()
    
    def apply_theme(self):
        """Apply current theme to the application"""
        colors = self.theme_manager.get_colors()
        
        # Apply main window style
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {colors['background']};
            }}
            QWidget {{
                background-color: {colors['background']};
                color: {colors['text_primary']};
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }}
        """)
        
        # Apply navbar style
        self.navbar.setStyleSheet(f"""
            QWidget {{
                background-color: {colors['surface']};
                border-bottom: 2px solid {colors['border']};
            }}
            QPushButton {{
                background-color: transparent;
                border: none;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: bold;
                color: {colors['text_primary']};
            }}
            QPushButton:hover {{
                background-color: {colors['surface_hover']};
                border-radius: 8px;
            }}
            QPushButton:pressed {{
                background-color: {colors['border_hover']};
            }}
        """)
        
        # Update logo color
        logo_label = self.navbar.findChildren(QLabel)[0]
        logo_label.setStyleSheet(f'color: {colors["primary"]};')
        
        # Update user label color
        self.user_label.setStyleSheet(f'color: {colors["text_secondary"]}; padding: 0 10px;')
        
        # Apply theme to charts (matplotlib style)
        import matplotlib.pyplot as plt
        plt.style.use('default' if self.theme_manager.current_theme == 'light' else 'dark_background')
