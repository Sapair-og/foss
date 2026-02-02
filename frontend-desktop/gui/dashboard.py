from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                               QPushButton, QScrollArea, QFrame, QGridLayout, QComboBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np
import seaborn as sns

class Dashboard(QWidget):
    """Dashboard widget showing overview statistics"""
    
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
        header = QLabel('Dashboard Overview')
        header_font = QFont()
        header_font.setPointSize(24)
        header_font.setBold(True)
        header.setFont(header_font)
        header.setStyleSheet('color: #667eea;')
        layout.addWidget(header)
        
        # Scroll area for content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        content_widget = QWidget()
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setSpacing(20)
        
        scroll.setWidget(content_widget)
        layout.addWidget(scroll)
        
        self.refresh()
    
    def refresh(self):
        """Refresh dashboard data"""
        # Clear existing content
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        try:
            stats = self.api_client.get_statistics()
            datasets = self.api_client.get_datasets()
            
            if stats['total_equipments'] == 0:
                self.show_empty_state()
            else:
                self.show_statistics(stats)
                self.show_charts(stats)
                self.show_recent_datasets(datasets)
        except Exception as e:
            error_label = QLabel(f'Error loading dashboard: {str(e)}')
            error_label.setStyleSheet('color: red; font-size: 16px;')
            self.content_layout.addWidget(error_label)
    
    def show_empty_state(self):
        """Show empty state"""
        empty_widget = QWidget()
        empty_layout = QVBoxLayout(empty_widget)
        empty_layout.setAlignment(Qt.AlignCenter)
        
        title = QLabel('Welcome to Chemical Equipment Visualizer')
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        empty_layout.addWidget(title)
        
        subtitle = QLabel('No data available yet. Upload your first dataset to get started!')
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #666; font-size: 14px; margin: 10px;')
        empty_layout.addWidget(subtitle)
        
        self.content_layout.addWidget(empty_widget)
    
    def show_statistics(self, stats):
        """Show statistics cards"""
        stats_grid = QGridLayout()
        stats_grid.setSpacing(20)
        
        cards = [
            ('📊', 'Total Datasets', stats['total_datasets']),
            ('⚙️', 'Total Equipment', stats['total_equipments']),
            ('💧', 'Avg Flowrate', f"{stats['average_flowrate']:.2f}"),
            ('🔧', 'Avg Pressure', f"{stats['average_pressure']:.2f}"),
        ]
        
        for i, (icon, title, value) in enumerate(cards):
            card = self.create_stat_card(icon, title, str(value))
            stats_grid.addWidget(card, i // 2, i % 2)
        
        stats_widget = QWidget()
        stats_widget.setLayout(stats_grid)
        self.content_layout.addWidget(stats_widget)
    
    def create_stat_card(self, icon, title, value):
        """Create a statistics card"""
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        card.setFrameShape(QFrame.Box)
        
        layout = QHBoxLayout(card)
        
        icon_label = QLabel(icon)
        icon_label.setStyleSheet('font-size: 48px;')
        layout.addWidget(icon_label)
        
        info_layout = QVBoxLayout()
        title_label = QLabel(title)
        title_label.setStyleSheet('color: #666; font-size: 12px;')
        info_layout.addWidget(title_label)
        
        value_label = QLabel(value)
        value_font = QFont()
        value_font.setPointSize(24)
        value_font.setBold(True)
        value_label.setFont(value_font)
        value_label.setStyleSheet('color: #333;')
        info_layout.addWidget(value_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        return card
    
    def show_charts(self, stats):
        """Show multiple chart types"""
        # First row: Distribution charts
        charts_row1 = QHBoxLayout()
        
        # Type distribution pie chart
        if stats['type_distribution']:
            pie_chart = self.create_pie_chart(stats['type_distribution'])
            charts_row1.addWidget(pie_chart)
        
        # Average parameters bar chart
        bar_chart = self.create_bar_chart(stats)
        charts_row1.addWidget(bar_chart)
        
        charts_widget1 = QWidget()
        charts_widget1.setLayout(charts_row1)
        self.content_layout.addWidget(charts_widget1)
        
        # Second row: Advanced charts
        charts_row2 = QHBoxLayout()
        
        # Donut chart for equipment distribution
        if stats['type_distribution']:
            donut_chart = self.create_donut_chart(stats['type_distribution'])
            charts_row2.addWidget(donut_chart)
        
        # Radar/Spider chart for parameters
        radar_chart = self.create_radar_chart(stats)
        charts_row2.addWidget(radar_chart)
        
        charts_widget2 = QWidget()
        charts_widget2.setLayout(charts_row2)
        self.content_layout.addWidget(charts_widget2)
        
        # Third row: Comparison charts
        if len(stats['type_distribution']) > 0:
            charts_row3 = QHBoxLayout()
            
            # Horizontal bar chart
            h_bar_chart = self.create_horizontal_bar_chart(stats['type_distribution'])
            charts_row3.addWidget(h_bar_chart)
            
            # Stacked comparison chart
            stacked_chart = self.create_stacked_chart(stats)
            charts_row3.addWidget(stacked_chart)
            
            charts_widget3 = QWidget()
            charts_widget3.setLayout(charts_row3)
            self.content_layout.addWidget(charts_widget3)
    
    def create_pie_chart(self, type_distribution):
        """Create pie chart for equipment types"""
        figure = Figure(figsize=(6, 4), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111)
        
        labels = [item['equipment_type'] for item in type_distribution]
        sizes = [item['count'] for item in type_distribution]
        colors = plt.cm.Set3(range(len(labels)))
        
        ax.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
        ax.set_title('Equipment Type Distribution', fontsize=14, fontweight='bold')
        figure.tight_layout()
        
        return canvas
    
    def create_bar_chart(self, stats):
        """Create bar chart for average parameters"""
        figure = Figure(figsize=(6, 4), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111)
        
        parameters = ['Flowrate', 'Pressure', 'Temperature']
        values = [
            stats['average_flowrate'],
            stats['average_pressure'],
            stats['average_temperature']
        ]
        
        bars = ax.bar(parameters, values, color=['#4bc0c0', '#36a2eb', '#ff6384'])
        ax.set_title('Average Parameters', fontsize=14, fontweight='bold')
        ax.set_ylabel('Value')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}', ha='center', va='bottom')
        
        figure.tight_layout()
        return canvas
    
    def show_recent_datasets(self, datasets):
        """Show recent datasets"""
        if not datasets:
            return
        
        header = QLabel('Recent Datasets')
        header_font = QFont()
        header_font.setPointSize(18)
        header_font.setBold(True)
        header.setFont(header_font)
        header.setStyleSheet('color: #333; margin-top: 20px;')
        self.content_layout.addWidget(header)
        
        for dataset in datasets:
            dataset_card = self.create_dataset_card(dataset)
            self.content_layout.addWidget(dataset_card)
    
    def create_dataset_card(self, dataset):
        """Create dataset card"""
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background: white;
                border: 2px solid #e0e0e0;
                border-radius: 12px;
                padding: 15px;
            }
            QFrame:hover {
                border-color: #667eea;
                background: #f8f9ff;
            }
        """)
        
        layout = QHBoxLayout(card)
        
        # Dataset info
        info_layout = QVBoxLayout()
        
        name_label = QLabel(dataset['name'])
        name_font = QFont()
        name_font.setPointSize(14)
        name_font.setBold(True)
        name_label.setFont(name_font)
        info_layout.addWidget(name_label)
        
        meta_label = QLabel(f"{dataset['total_records']} records • Uploaded: {dataset['uploaded_at'][:10]}")
        meta_label.setStyleSheet('color: #666; font-size: 12px;')
        info_layout.addWidget(meta_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        # View button
        btn_view = QPushButton('View Details →')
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
        layout.addWidget(btn_view)
        
        return card
    
    def create_donut_chart(self, type_distribution):
        """Create donut chart for equipment types"""
        figure = Figure(figsize=(6, 4), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111)
        
        labels = [item['equipment_type'] for item in type_distribution]
        sizes = [item['count'] for item in type_distribution]
        colors = ['#667eea', '#4bc0c0', '#ff6384', '#ffce56', '#36a2eb', '#9966ff']
        
        # Create donut chart
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', 
                                            colors=colors[:len(labels)], startangle=90,
                                            wedgeprops=dict(width=0.5, edgecolor='white'))
        
        # Style the text
        for text in texts:
            text.set_fontsize(10)
            text.set_fontweight('bold')
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(9)
        
        ax.set_title('Equipment Distribution (Donut)', fontsize=14, fontweight='bold', pad=20)
        figure.tight_layout()
        
        return canvas
    
    def create_radar_chart(self, stats):
        """Create radar/spider chart for parameters"""
        figure = Figure(figsize=(6, 4), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111, projection='polar')
        
        # Parameters
        categories = ['Flowrate', 'Pressure', 'Temperature']
        values = [
            stats['average_flowrate'],
            stats['average_pressure'],
            stats['average_temperature']
        ]
        
        # Normalize values to 0-100 scale for better visualization
        max_val = max(values) if max(values) > 0 else 1
        normalized_values = [(v / max_val) * 100 for v in values]
        
        # Number of variables
        num_vars = len(categories)
        
        # Compute angle for each axis
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        normalized_values += normalized_values[:1]
        angles += angles[:1]
        
        # Plot
        ax.plot(angles, normalized_values, 'o-', linewidth=2, color='#667eea', label='Average')
        ax.fill(angles, normalized_values, alpha=0.25, color='#667eea')
        
        # Fix axis to go from 0 to 100
        ax.set_ylim(0, 100)
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, fontsize=10, fontweight='bold')
        ax.set_title('Parameter Analysis (Radar)', fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, linestyle='--', alpha=0.7)
        
        figure.tight_layout()
        return canvas
    
    def create_horizontal_bar_chart(self, type_distribution):
        """Create horizontal bar chart for equipment counts"""
        figure = Figure(figsize=(6, 4), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111)
        
        labels = [item['equipment_type'] for item in type_distribution]
        counts = [item['count'] for item in type_distribution]
        colors = ['#667eea', '#4bc0c0', '#ff6384', '#ffce56', '#36a2eb', '#9966ff']
        
        # Create horizontal bar chart
        bars = ax.barh(labels, counts, color=colors[:len(labels)], edgecolor='white', linewidth=2)
        
        # Add value labels
        for i, (bar, count) in enumerate(zip(bars, counts)):
            width = bar.get_width()
            ax.text(width, bar.get_y() + bar.get_height()/2, f' {count}',
                   ha='left', va='center', fontweight='bold', fontsize=10)
        
        ax.set_xlabel('Count', fontweight='bold')
        ax.set_title('Equipment Count by Type', fontsize=14, fontweight='bold', pad=15)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        figure.tight_layout()
        return canvas
    
    def create_stacked_chart(self, stats):
        """Create stacked bar chart comparing parameters"""
        figure = Figure(figsize=(6, 4), facecolor='white')
        canvas = FigureCanvas(figure)
        ax = figure.add_subplot(111)
        
        # Data
        categories = ['Current\nAverages']
        flowrate = [stats['average_flowrate']]
        pressure = [stats['average_pressure'] * 10]  # Scale for visibility
        temperature = [stats['average_temperature']]
        
        # Width of bars
        width = 0.6
        
        # Create stacked bars
        p1 = ax.bar(categories, flowrate, width, label='Flowrate', color='#4bc0c0')
        p2 = ax.bar(categories, pressure, width, bottom=flowrate, label='Pressure (×10)', color='#36a2eb')
        p3 = ax.bar(categories, temperature, width, 
                   bottom=[f + p for f, p in zip(flowrate, pressure)], 
                   label='Temperature', color='#ff6384')
        
        ax.set_ylabel('Values', fontweight='bold')
        ax.set_title('Stacked Parameter Comparison', fontsize=14, fontweight='bold', pad=15)
        ax.legend(loc='upper right', frameon=True, shadow=True)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        figure.tight_layout()
        return canvas
