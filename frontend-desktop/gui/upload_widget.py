from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                               QPushButton, QLineEdit, QFileDialog, QMessageBox, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QDragEnterEvent, QDropEvent
import os
import requests

class UploadWidget(QWidget):
    """Widget for uploading CSV files"""
    
    upload_success = pyqtSignal(int)
    
    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.selected_file = None
        self.init_ui()
    
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        
        # Title
        title = QLabel('Upload Dataset')
        title_font = QFont()
        title_font.setPointSize(24)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setStyleSheet('color: #667eea;')
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Description
        desc = QLabel('Upload a CSV or Excel file containing chemical equipment data')
        desc.setStyleSheet('color: #666; font-size: 14px;')
        desc.setAlignment(Qt.AlignCenter)
        layout.addWidget(desc)
        
        # Dataset name input
        name_layout = QHBoxLayout()
        name_label = QLabel('Dataset Name:')
        name_label.setStyleSheet('font-weight: bold; font-size: 14px;')
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText('Enter dataset name')
        self.name_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #667eea;
            }
        """)
        name_layout.addWidget(name_label)
        name_layout.addWidget(self.name_input, 1)
        layout.addLayout(name_layout)
        
        # File drop zone
        self.drop_zone = QFrame()
        self.drop_zone.setFixedHeight(300)
        self.drop_zone.setAcceptDrops(True)
        self.drop_zone.setStyleSheet("""
            QFrame {
                border: 3px dashed #d0d0d0;
                border-radius: 12px;
                background: #fafafa;
            }
        """)
        
        drop_layout = QVBoxLayout(self.drop_zone)
        drop_layout.setAlignment(Qt.AlignCenter)
        
        self.file_icon = QLabel('📁')
        self.file_icon.setStyleSheet('font-size: 64px;')
        self.file_icon.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(self.file_icon)
        
        self.file_label = QLabel('Drag and drop your file here')
        self.file_label.setStyleSheet('color: #333; font-size: 16px; font-weight: bold;')
        self.file_label.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(self.file_label)
        
        or_label = QLabel('or')
        or_label.setStyleSheet('color: #888;')
        or_label.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(or_label)
        
        btn_browse = QPushButton('Browse Files')
        btn_browse.setStyleSheet("""
            QPushButton {
                background-color: #667eea;
                color: white;
                border: none;
                padding: 12px 32px;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5568d3;
            }
        """)
        btn_browse.clicked.connect(self.browse_file)
        drop_layout.addWidget(btn_browse, alignment=Qt.AlignCenter)
        
        requirements = QLabel('Accepts CSV, XLS, XLSX files')
        requirements.setStyleSheet('color: #888; font-size: 12px; margin-top: 10px;')
        requirements.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(requirements)
        
        layout.addWidget(self.drop_zone)
        
        # Format info
        format_info = QFrame()
        format_info.setStyleSheet("""
            QFrame {
                background: #f8f9ff;
                border-left: 4px solid #667eea;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        format_layout = QVBoxLayout(format_info)
        
        format_title = QLabel('Required CSV Format:')
        format_title.setStyleSheet('font-weight: bold; font-size: 13px;')
        format_layout.addWidget(format_title)
        
        format_example = QLabel('Equipment Name, Type, Flowrate, Pressure, Temperature')
        format_example.setStyleSheet('font-family: monospace; color: #667eea; font-size: 12px;')
        format_layout.addWidget(format_example)
        
        layout.addWidget(format_info)
        
        # Upload button
        self.btn_upload = QPushButton('Upload Dataset')
        self.btn_upload.setEnabled(False)
        self.btn_upload.setStyleSheet("""
            QPushButton {
                background-color: #667eea;
                color: white;
                border: none;
                padding: 14px;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover:enabled {
                background-color: #5568d3;
            }
            QPushButton:disabled {
                background-color: #ccc;
            }
        """)
        self.btn_upload.clicked.connect(self.upload_file)
        layout.addWidget(self.btn_upload)
        
        # Enable drag and drop
        self.drop_zone.dragEnterEvent = self.drag_enter_event
        self.drop_zone.dropEvent = self.drop_event
    
    def browse_file(self):
        """Browse for file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            'Select CSV File',
            '',
            'Data Files (*.csv *.xlsx *.xls)'
        )
        
        if file_path:
            self.set_selected_file(file_path)
    
    def drag_enter_event(self, event: QDragEnterEvent):
        """Handle drag enter"""
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.drop_zone.setStyleSheet("""
                QFrame {
                    border: 3px dashed #667eea;
                    border-radius: 12px;
                    background: #f0f4ff;
                }
            """)
    
    def drop_event(self, event: QDropEvent):
        """Handle drop event"""
        self.drop_zone.setStyleSheet("""
            QFrame {
                border: 3px dashed #d0d0d0;
                border-radius: 12px;
                background: #fafafa;
            }
        """)
        
        files = [u.toLocalFile() for u in event.mimeData().urls()]
        if files:
            file_path = files[0]
            if file_path.endswith(('.csv', '.xlsx', '.xls')):
                self.set_selected_file(file_path)
            else:
                QMessageBox.warning(self, 'Error', 'Please upload a CSV or Excel file')
    
    def set_selected_file(self, file_path):
        """Set selected file"""
        self.selected_file = file_path
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path) / 1024  # KB
        
        self.file_icon.setText('✅')
        self.file_label.setText(f'{file_name}\n{file_size:.2f} KB')
        self.btn_upload.setEnabled(True)
        
        if not self.name_input.text():
            self.name_input.setText(os.path.splitext(file_name)[0])
        
        self.drop_zone.setStyleSheet("""
            QFrame {
                border: 3px solid #4caf50;
                border-radius: 12px;
                background: #f1f8f4;
            }
        """)
    
    def upload_file(self):
        """Upload file"""
        if not self.selected_file:
            QMessageBox.warning(self, 'Error', 'Please select a file first')
            return
        
        dataset_name = self.name_input.text().strip()
        if not dataset_name:
            QMessageBox.warning(self, 'Error', 'Please enter a dataset name')
            return
        
        try:
            self.btn_upload.setEnabled(False)
            self.btn_upload.setText('Uploading...')
            
            result = self.api_client.upload_csv(self.selected_file, dataset_name)
            
            QMessageBox.information(self, 'Success', 'File uploaded successfully!')
            dataset_id = result['dataset']['id']
            
            # Reset form
            self.selected_file = None
            self.name_input.clear()
            self.file_icon.setText('📁')
            self.file_label.setText('Drag and drop your file here')
            self.drop_zone.setStyleSheet("""
                QFrame {
                    border: 3px dashed #d0d0d0;
                    border-radius: 12px;
                    background: #fafafa;
                }
            """)
            
            self.upload_success.emit(dataset_id)
            
        except requests.exceptions.ConnectionError as e:
            QMessageBox.critical(self, 'Connection Error', 
                'Cannot connect to the backend server.\n\n'
                'Please make sure the Django backend is running on http://localhost:8000\n\n'
                'Start it with: python manage.py runserver')
        except requests.exceptions.HTTPError as e:
            error_msg = str(e)
            if e.response is not None:
                try:
                    error_data = e.response.json()
                    if 'error' in error_data:
                        error_msg = error_data['error']
                except:
                    error_msg = e.response.text
            QMessageBox.critical(self, 'Upload Error', 
                f'Server returned an error:\n\n{error_msg}')
        except Exception as e:
            QMessageBox.critical(self, 'Error', 
                f'Upload failed:\n\n{str(e)}\n\n'
                f'Error type: {type(e).__name__}')
        finally:
            self.btn_upload.setEnabled(True)
            self.btn_upload.setText('Upload Dataset')
