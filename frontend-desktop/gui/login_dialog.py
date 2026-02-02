from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                               QLineEdit, QPushButton, QTabWidget, QWidget, QMessageBox, QGraphicsDropShadowEffect)
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QColor

class LoginDialog(QDialog):
    """Login/Register dialog with modern, beautiful design"""
    
    def __init__(self, api_client, parent=None):
        super().__init__(parent)
        self.api_client = api_client
        self.user_data = None
        self.theme = 'light'  # Default theme
        self.init_ui()
    
    def init_ui(self):
        """Initialize the UI with modern, beautiful design"""
        self.setWindowTitle('Chemical Equipment Visualizer')
        self.setFixedSize(500, 650)
        self.setModal(True)
        
        # Remove window frame for modern look
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # Main container
        container = QWidget(self)
        container.setObjectName("container")
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(0, 0, 0, 0)
        
        # Add shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setOffset(0, 10)
        container.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Content widget
        content = QWidget()
        content.setObjectName("content")
        content_layout = QVBoxLayout(content)
        content_layout.setSpacing(25)
        content_layout.setContentsMargins(40, 40, 40, 40)
        
        # Header section
        header_layout = QVBoxLayout()
        header_layout.setSpacing(8)
        
        # Icon/Logo
        logo_label = QLabel('🧪')
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setStyleSheet('font-size: 64px;')
        header_layout.addWidget(logo_label)
        
        # Title
        title = QLabel('Chemical Equipment')
        title_font = QFont()
        title_font.setPointSize(24)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet('color: #667eea; margin: 0;')
        header_layout.addWidget(title)
        
        # Subtitle
        subtitle = QLabel('Visualizer')
        subtitle_font = QFont()
        subtitle_font.setPointSize(18)
        subtitle.setFont(subtitle_font)
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #764ba2; margin-bottom: 10px;')
        header_layout.addWidget(subtitle)
        
        # Welcome message
        welcome = QLabel('Welcome back! Please login to continue')
        welcome.setAlignment(Qt.AlignCenter)
        welcome.setStyleSheet('color: #718096; font-size: 13px;')
        header_layout.addWidget(welcome)
        
        content_layout.addLayout(header_layout)
        
        # Tab widget for Login/Register
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(self.get_tab_style())
        
        # Login tab
        login_widget = self.create_login_tab()
        self.tabs.addTab(login_widget, '🔐 Login')
        
        # Register tab
        register_widget = self.create_register_tab()
        self.tabs.addTab(register_widget, '📝 Register')
        
        content_layout.addWidget(self.tabs)
        
        # Close button
        close_layout = QHBoxLayout()
        close_layout.addStretch()
        close_btn = QPushButton('✕')
        close_btn.setFixedSize(32, 32)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                color: #a0aec0;
                font-size: 20px;
                border-radius: 16px;
            }
            QPushButton:hover {
                background-color: #fee;
                color: #f56565;
            }
        """)
        close_btn.clicked.connect(self.reject)
        close_layout.addWidget(close_btn)
        content_layout.insertLayout(0, close_layout)
        
        layout.addWidget(content)
        
        # Apply main stylesheet
        self.setStyleSheet(self.get_dialog_style())
    
    def create_login_tab(self):
        """Create login tab with modern design"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(25, 30, 25, 30)
        layout.setSpacing(20)
        
        # Username field
        username_label = QLabel('Username')
        username_label.setStyleSheet('color: #4a5568; font-weight: 600; font-size: 13px;')
        layout.addWidget(username_label)
        
        self.login_username = QLineEdit()
        self.login_username.setPlaceholderText('Enter your username')
        self.login_username.setFixedHeight(48)
        self.login_username.setStyleSheet(self.input_style())
        layout.addWidget(self.login_username)
        
        # Password field
        password_label = QLabel('Password')
        password_label.setStyleSheet('color: #4a5568; font-weight: 600; font-size: 13px; margin-top: 8px;')
        layout.addWidget(password_label)
        
        self.login_password = QLineEdit()
        self.login_password.setPlaceholderText('Enter your password')
        self.login_password.setEchoMode(QLineEdit.Password)
        self.login_password.setFixedHeight(48)
        self.login_password.setStyleSheet(self.input_style())
        self.login_password.returnPressed.connect(self.handle_login)
        layout.addWidget(self.login_password)
        
        layout.addSpacing(15)
        
        # Login button with gradient effect
        btn_login = QPushButton('Login to Account')
        btn_login.setFixedHeight(50)
        btn_login.setCursor(Qt.PointingHandCursor)
        btn_login.setStyleSheet(self.button_style())
        btn_login.clicked.connect(self.handle_login)
        layout.addWidget(btn_login)
        
        # Footer text
        footer = QLabel('Don\'t have an account? Switch to Register tab')
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet('color: #a0aec0; font-size: 12px; margin-top: 15px;')
        layout.addWidget(footer)
        
        layout.addStretch()
        
        return widget
    
    def create_register_tab(self):
        """Create register tab with modern design"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(25, 30, 25, 30)
        layout.setSpacing(18)
        
        # Username field
        username_label = QLabel('Username')
        username_label.setStyleSheet('color: #4a5568; font-weight: 600; font-size: 13px;')
        layout.addWidget(username_label)
        
        self.reg_username = QLineEdit()
        self.reg_username.setPlaceholderText('Choose a username')
        self.reg_username.setFixedHeight(48)
        self.reg_username.setStyleSheet(self.input_style())
        layout.addWidget(self.reg_username)
        
        # Email field
        email_label = QLabel('Email (optional)')
        email_label.setStyleSheet('color: #4a5568; font-weight: 600; font-size: 13px;')
        layout.addWidget(email_label)
        
        self.reg_email = QLineEdit()
        self.reg_email.setPlaceholderText('your.email@example.com')
        self.reg_email.setFixedHeight(48)
        self.reg_email.setStyleSheet(self.input_style())
        layout.addWidget(self.reg_email)
        
        # Password field
        password_label = QLabel('Password')
        password_label.setStyleSheet('color: #4a5568; font-weight: 600; font-size: 13px;')
        layout.addWidget(password_label)
        
        self.reg_password = QLineEdit()
        self.reg_password.setPlaceholderText('Create a strong password')
        self.reg_password.setEchoMode(QLineEdit.Password)
        self.reg_password.setFixedHeight(48)
        self.reg_password.setStyleSheet(self.input_style())
        layout.addWidget(self.reg_password)
        
        # Confirm Password field
        confirm_label = QLabel('Confirm Password')
        confirm_label.setStyleSheet('color: #4a5568; font-weight: 600; font-size: 13px;')
        layout.addWidget(confirm_label)
        
        self.reg_confirm = QLineEdit()
        self.reg_confirm.setPlaceholderText('Re-enter your password')
        self.reg_confirm.setEchoMode(QLineEdit.Password)
        self.reg_confirm.setFixedHeight(48)
        self.reg_confirm.setStyleSheet(self.input_style())
        self.reg_confirm.returnPressed.connect(self.handle_register)
        layout.addWidget(self.reg_confirm)
        
        layout.addSpacing(10)
        
        # Register button
        btn_register = QPushButton('Create Account')
        btn_register.setFixedHeight(50)
        btn_register.setCursor(Qt.PointingHandCursor)
        btn_register.setStyleSheet(self.button_style())
        btn_register.clicked.connect(self.handle_register)
        layout.addWidget(btn_register)
        
        # Footer text
        footer = QLabel('Already have an account? Switch to Login tab')
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet('color: #a0aec0; font-size: 12px; margin-top: 10px;')
        layout.addWidget(footer)
        
        layout.addStretch()
        
        return widget
    
    def handle_login(self):
        """Handle login"""
        username = self.login_username.text().strip()
        password = self.login_password.text()
        
        if not username or not password:
            QMessageBox.warning(self, 'Error', 'Please enter both username and password')
            return
        
        try:
            result = self.api_client.login(username, password)
            self.user_data = result['user']
            QMessageBox.information(self, 'Success', 'Login successful!')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Login failed: {str(e)}')
    
    def handle_register(self):
        """Handle registration"""
        username = self.reg_username.text().strip()
        email = self.reg_email.text().strip()
        password = self.reg_password.text()
        confirm = self.reg_confirm.text()
        
        if not username or not password:
            QMessageBox.warning(self, 'Error', 'Username and password are required')
            return
        
        if password != confirm:
            QMessageBox.warning(self, 'Error', 'Passwords do not match')
            return
        
        try:
            result = self.api_client.register(username, password, email)
            self.user_data = result['user']
            QMessageBox.information(self, 'Success', 'Registration successful!')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Registration failed: {str(e)}')
    
    def get_dialog_style(self):
        """Return main dialog stylesheet"""
        return """
            QDialog {
                background-color: transparent;
            }
            #content {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffffff, stop:1 #f7fafc);
                border-radius: 20px;
            }
        """
    
    def get_tab_style(self):
        """Return tab widget stylesheet"""
        return """
            QTabWidget::pane {
                border: none;
                background: transparent;
                border-radius: 12px;
            }
            QTabBar::tab {
                background: #f7fafc;
                color: #718096;
                padding: 14px 28px;
                margin-right: 8px;
                border-top-left-radius: 10px;
                border-top-right-radius: 10px;
                font-weight: 600;
                font-size: 14px;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
            }
            QTabBar::tab:hover:!selected {
                background: #e2e8f0;
            }
        """
    
    def input_style(self):
        """Return input field style with modern design"""
        return """
            QLineEdit {
                background-color: #f7fafc;
                color: #2d3748;
                border: 2px solid #e2e8f0;
                border-radius: 10px;
                padding: 12px 16px;
                font-size: 14px;
                font-weight: 500;
            }
            QLineEdit:focus {
                border-color: #667eea;
                background-color: #ffffff;
            }
            QLineEdit:hover {
                border-color: #cbd5e0;
            }
        """
    
    def button_style(self):
        """Return button style with gradient"""
        return """
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 15px;
                font-weight: bold;
                letter-spacing: 0.5px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #5568d3, stop:1 #6b3f99);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4451b8, stop:1 #5a3380);
            }
        """
