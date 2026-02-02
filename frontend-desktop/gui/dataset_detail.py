from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                               QPushButton, QScrollArea, QFrame, QTableWidget, 
                               QTableWidgetItem, QTabWidget, QFileDialog, QMessageBox, QGridLayout)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class DatasetDetail(QWidget):
    """Widget showing dataset details"""
    
    back_clicked = pyqtSignal()
    
    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.current_dataset = None
        self.current_summary = None
        self.init_ui()
    
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Header
        header_layout = QHBoxLayout()
        
        btn_back = QPushButton('← Back')
        btn_back.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        btn_back.clicked.connect(self.back_clicked.emit)
        header_layout.addWidget(btn_back)
        
        self.title_label = QLabel()
        title_font = QFont()
        title_font.setPointSize(20)
        title_font.setBold(True)
        self.title_label.setFont(title_font)
        self.title_label.setStyleSheet('color: #667eea;')
        header_layout.addWidget(self.title_label)
        
        header_layout.addStretch()
        
        btn_pdf = QPushButton('📄 Download PDF')
        btn_pdf.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #218838;
            }
        """)
        btn_pdf.clicked.connect(self.download_pdf)
        header_layout.addWidget(btn_pdf)
        
        layout.addLayout(header_layout)
        
        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                background: white;
            }
            QTabBar::tab {
                background: #f0f0f0;
                padding: 12px 24px;
                margin-right: 4px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: white;
                color: #667eea;
            }
        """)
        
        # Overview tab
        self.overview_widget = QWidget()
        self.overview_layout = QVBoxLayout(self.overview_widget)
        self.tabs.addTab(self.overview_widget, 'Overview')
        
        # Data table tab
        self.table_widget = QWidget()
        self.table_layout = QVBoxLayout(self.table_widget)
        self.tabs.addTab(self.table_widget, 'Data Table')
        
        # Charts tab
        self.charts_widget = QWidget()
        self.charts_layout = QVBoxLayout(self.charts_widget)
        self.tabs.addTab(self.charts_widget, 'Charts')
        
        layout.addWidget(self.tabs)
    
    def load_dataset(self, dataset_id):
        """Load dataset details"""
        try:
            self.current_dataset = self.api_client.get_dataset(dataset_id)
            self.current_summary = self.api_client.get_dataset_summary(dataset_id)
            self.display_data()
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load dataset: {str(e)}')
    
    def display_data(self):
        """Display dataset data"""
        if not self.current_dataset or not self.current_summary:
            return
        
        self.title_label.setText(self.current_dataset['name'])
        
        # Clear existing content
        self.clear_layout(self.overview_layout)
        self.clear_layout(self.table_layout)
        self.clear_layout(self.charts_layout)
        
        # Display overview
        self.display_overview()
        
        # Display table
        self.display_table()
        
        # Display charts
        self.display_charts()
    
    def clear_layout(self, layout):
        """Clear all widgets from layout"""
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
    
    def display_overview(self):
        """Display overview tab"""
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setSpacing(20)
        
        # Summary cards
        stats_grid = QGridLayout()
        stats_grid.setSpacing(20)
        
        cards = [
            ('Total Records', str(self.current_summary['total_count'])),
            ('Avg Flowrate', f"{self.current_summary['average_flowrate']:.2f}"),
            ('Avg Pressure', f"{self.current_summary['average_pressure']:.2f}"),
            ('Avg Temperature', f"{self.current_summary['average_temperature']:.2f}"),
        ]
        
        for i, (title, value) in enumerate(cards):
            card = self.create_summary_card(title, value)
            stats_grid.addWidget(card, i // 2, i % 2)
        
        stats_widget = QWidget()
        stats_widget.setLayout(stats_grid)
        content_layout.addWidget(stats_widget)
        
        # Charts
        charts_layout = QHBoxLayout()
        
        if self.current_summary['type_distribution']:
            pie_chart = self.create_pie_chart(self.current_summary['type_distribution'])
            charts_layout.addWidget(pie_chart)
        
        bar_chart = self.create_bar_chart()
        charts_layout.addWidget(bar_chart)
        
        charts_widget = QWidget()
        charts_widget.setLayout(charts_layout)
        content_layout.addWidget(charts_widget)
        
        scroll.setWidget(content)
        self.overview_layout.addWidget(scroll)
    
    def create_summary_card(self, title, value):
        """Create summary card"""
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background: white;
                border: 2px solid #e0e0e0;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        
        layout = QVBoxLayout(card)
        
        title_label = QLabel(title)
        title_label.setStyleSheet('color: #666; font-size: 13px;')
        layout.addWidget(title_label)
        
        value_label = QLabel(value)
        value_font = QFont()
        value_font.setPointSize(24)
        value_font.setBold(True)
        value_label.setFont(value_font)
        value_label.setStyleSheet('color: #667eea;')
        layout.addWidget(value_label)
        
        return card
    
    def display_table(self):
        """Display data table"""
        table = QTableWidget()
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature'])
        table.setRowCount(len(self.current_dataset['equipments']))
        
        for i, equipment in enumerate(self.current_dataset['equipments']):
            table.setItem(i, 0, QTableWidgetItem(equipment['equipment_name']))
            table.setItem(i, 1, QTableWidgetItem(equipment['equipment_type']))
            table.setItem(i, 2, QTableWidgetItem(f"{equipment['flowrate']:.2f}"))
            table.setItem(i, 3, QTableWidgetItem(f"{equipment['pressure']:.2f}"))
            table.setItem(i, 4, QTableWidgetItem(f"{equipment['temperature']:.2f}"))
        
        table.setStyleSheet("""
            QTableWidget {
                background: white;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
            }
            QHeaderView::section {
                background-color: #667eea;
                color: white;
                padding: 8px;
                font-weight: bold;
            }
        """)
        
        table.resizeColumnsToContents()
        table.horizontalHeader().setStretchLastSection(True)
        
        self.table_layout.addWidget(table)
    
    def display_charts(self):
        """Display charts tab"""
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setSpacing(20)
        
        if self.current_summary['type_distribution']:
            pie_title = QLabel('Equipment Type Distribution')
            pie_title.setStyleSheet('font-size: 16px; font-weight: bold; color: #333;')
            pie_title.setAlignment(Qt.AlignCenter)
            content_layout.addWidget(pie_title)
            
            pie_chart = self.create_pie_chart(self.current_summary['type_distribution'])
            content_layout.addWidget(pie_chart)
        
        bar_title = QLabel('Average Parameters Comparison')
        bar_title.setStyleSheet('font-size: 16px; font-weight: bold; color: #333;')
        bar_title.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(bar_title)
        
        bar_chart = self.create_bar_chart()
        content_layout.addWidget(bar_chart)
        
        scroll.setWidget(content)
        self.charts_layout.addWidget(scroll)
    
    def create_pie_chart(self, type_distribution):
        """Create pie chart"""
        figure = Figure(figsize=(8, 6), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111)
        
        labels = [item['equipment_type'] for item in type_distribution]
        sizes = [item['count'] for item in type_distribution]
        colors = plt.cm.Set3(range(len(labels)))
        
        ax.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
        ax.set_title('Equipment Type Distribution', fontsize=14, fontweight='bold')
        figure.tight_layout()
        
        return canvas
    
    def create_bar_chart(self):
        """Create bar chart"""
        figure = Figure(figsize=(8, 6), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111)
        
        parameters = ['Flowrate', 'Pressure', 'Temperature']
        values = [
            self.current_summary['average_flowrate'],
            self.current_summary['average_pressure'],
            self.current_summary['average_temperature']
        ]
        
        bars = ax.bar(parameters, values, color=['#4bc0c0', '#36a2eb', '#ff6384'])
        ax.set_title('Average Parameters', fontsize=14, fontweight='bold')
        ax.set_ylabel('Value')
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}', ha='center', va='bottom')
        
        figure.tight_layout()
        return canvas
    
    def download_pdf(self):
        """Download PDF report"""
        if not self.current_dataset:
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            'Save PDF Report',
            f"{self.current_dataset['name']}_report.pdf",
            'PDF Files (*.pdf)'
        )
        
        if file_path:
            try:
                self.api_client.download_pdf(self.current_dataset['id'], file_path)
                QMessageBox.information(self, 'Success', f'PDF saved to {file_path}')
            except Exception as e:
                QMessageBox.critical(self, 'Error', f'Failed to download PDF: {str(e)}')
