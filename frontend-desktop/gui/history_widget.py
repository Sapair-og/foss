from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                               QPushButton, QScrollArea, QFrame, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

class HistoryWidget(QWidget):
    """Widget showing dataset history"""
    
    dataset_selected = pyqtSignal(int)
    
    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.init_ui()
    
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Header
        header_layout = QVBoxLayout()
        
        title = QLabel('Dataset History')
        title_font = QFont()
        title_font.setPointSize(24)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setStyleSheet('color: #667eea;')
        header_layout.addWidget(title)
        
        subtitle = QLabel('Last 5 uploaded datasets')
        subtitle.setStyleSheet('color: #666; font-size: 14px;')
        header_layout.addWidget(subtitle)
        
        layout.addLayout(header_layout)
        
        # Scroll area for datasets
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        
        scroll.setWidget(self.content_widget)
        layout.addWidget(scroll)
        
        self.refresh()
    
    def refresh(self):
        """Refresh dataset list"""
        # Clear existing content
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        try:
            datasets = self.api_client.get_datasets()
            
            if not datasets:
                self.show_empty_state()
            else:
                for dataset in datasets:
                    card = self.create_dataset_card(dataset)
                    self.content_layout.addWidget(card)
                
                self.content_layout.addStretch()
        except Exception as e:
            error_label = QLabel(f'Error loading history: {str(e)}')
            error_label.setStyleSheet('color: red; font-size: 16px;')
            self.content_layout.addWidget(error_label)
    
    def show_empty_state(self):
        """Show empty state"""
        empty_widget = QWidget()
        empty_layout = QVBoxLayout(empty_widget)
        empty_layout.setAlignment(Qt.AlignCenter)
        
        title = QLabel('No datasets found')
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        empty_layout.addWidget(title)
        
        subtitle = QLabel('Upload your first dataset to get started')
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #666; font-size: 14px;')
        empty_layout.addWidget(subtitle)
        
        self.content_layout.addWidget(empty_widget)
    
    def create_dataset_card(self, dataset):
        """Create dataset card"""
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background: white;
                border: 2px solid #e0e0e0;
                border-radius: 12px;
                padding: 20px;
            }
            QFrame:hover {
                border-color: #667eea;
                background: #f8f9ff;
            }
        """)
        
        layout = QVBoxLayout(card)
        layout.setSpacing(12)
        
        # Header with name and badge
        header_layout = QHBoxLayout()
        
        name_label = QLabel(dataset['name'])
        name_font = QFont()
        name_font.setPointSize(14)
        name_font.setBold(True)
        name_label.setFont(name_font)
        header_layout.addWidget(name_label)
        
        header_layout.addStretch()
        
        badge = QLabel(f"{dataset['total_records']} records")
        badge.setStyleSheet("""
            background-color: #667eea;
            color: white;
            padding: 6px 12px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: bold;
        """)
        header_layout.addWidget(badge)
        
        layout.addLayout(header_layout)
        
        # Info rows
        info_layout = QVBoxLayout()
        info_layout.setSpacing(6)
        
        upload_info = QLabel(f"📅 Uploaded: {dataset['uploaded_at'][:10]} {dataset['uploaded_at'][11:19]}")
        upload_info.setStyleSheet('color: #666; font-size: 13px;')
        info_layout.addWidget(upload_info)
        
        if dataset.get('uploaded_by_username'):
            user_info = QLabel(f"👤 By: {dataset['uploaded_by_username']}")
            user_info.setStyleSheet('color: #666; font-size: 13px;')
            info_layout.addWidget(user_info)
        
        layout.addLayout(info_layout)
        
        # Action buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        
        btn_view = QPushButton('View Details')
        btn_view.setStyleSheet("""
            QPushButton {
                background-color: #667eea;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5568d3;
            }
        """)
        btn_view.clicked.connect(lambda: self.dataset_selected.emit(dataset['id']))
        btn_layout.addWidget(btn_view)
        
        btn_delete = QPushButton('Delete')
        btn_delete.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        btn_delete.clicked.connect(lambda: self.delete_dataset(dataset['id'], dataset['name']))
        btn_layout.addWidget(btn_delete)
        
        layout.addLayout(btn_layout)
        
        return card
    
    def delete_dataset(self, dataset_id, dataset_name):
        """Delete dataset"""
        reply = QMessageBox.question(
            self,
            'Confirm Delete',
            f'Are you sure you want to delete "{dataset_name}"?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                self.api_client.delete_dataset(dataset_id)
                QMessageBox.information(self, 'Success', 'Dataset deleted successfully')
                self.refresh()
            except Exception as e:
                QMessageBox.critical(self, 'Error', f'Failed to delete dataset: {str(e)}')
