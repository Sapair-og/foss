"""Theme Manager for Light/Dark Mode Support"""

class ThemeManager:
    """Manages application themes (light/dark mode)"""
    
    def __init__(self):
        self.current_theme = 'light'
    
    def toggle_theme(self):
        """Toggle between light and dark theme"""
        self.current_theme = 'dark' if self.current_theme == 'light' else 'light'
        return self.current_theme
    
    def get_current_theme(self):
        """Get current theme name"""
        return self.current_theme
    
    def set_theme(self, theme_name):
        """Set specific theme"""
        if theme_name in ['light', 'dark']:
            self.current_theme = theme_name
    
    # Color Palettes
    def get_colors(self):
        """Get color palette for current theme"""
        if self.current_theme == 'dark':
            return self.dark_colors()
        return self.light_colors()
    
    def light_colors(self):
        """Light theme color palette"""
        return {
            'primary': '#667eea',
            'primary_hover': '#5568d3',
            'primary_pressed': '#4451b8',
            'secondary': '#764ba2',
            'background': '#f5f7fa',
            'surface': '#ffffff',
            'surface_hover': '#f8f9ff',
            'text_primary': '#2d3748',
            'text_secondary': '#718096',
            'text_tertiary': '#a0aec0',
            'border': '#e2e8f0',
            'border_hover': '#cbd5e0',
            'success': '#48bb78',
            'warning': '#ed8936',
            'error': '#f56565',
            'info': '#4299e1',
            'chart_1': '#667eea',
            'chart_2': '#4bc0c0',
            'chart_3': '#ff6384',
            'chart_4': '#ffce56',
            'chart_5': '#36a2eb',
            'chart_6': '#9966ff',
        }
    
    def dark_colors(self):
        """Dark theme color palette"""
        return {
            'primary': '#818cf8',
            'primary_hover': '#6366f1',
            'primary_pressed': '#4f46e5',
            'secondary': '#a78bfa',
            'background': '#0f172a',
            'surface': '#1e293b',
            'surface_hover': '#334155',
            'text_primary': '#f1f5f9',
            'text_secondary': '#cbd5e1',
            'text_tertiary': '#94a3b8',
            'border': '#334155',
            'border_hover': '#475569',
            'success': '#34d399',
            'warning': '#fbbf24',
            'error': '#f87171',
            'info': '#60a5fa',
            'chart_1': '#818cf8',
            'chart_2': '#34d399',
            'chart_3': '#f472b6',
            'chart_4': '#fbbf24',
            'chart_5': '#60a5fa',
            'chart_6': '#a78bfa',
        }
    
    # Stylesheet generators
    def get_main_window_style(self):
        """Get main window stylesheet"""
        colors = self.get_colors()
        return f"""
            QMainWindow {{
                background-color: {colors['background']};
            }}
            QWidget {{
                background-color: {colors['background']};
                color: {colors['text_primary']};
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            }}
            QLabel {{
                color: {colors['text_primary']};
            }}
        """
    
    def get_button_style(self, variant='primary'):
        """Get button stylesheet"""
        colors = self.get_colors()
        
        if variant == 'primary':
            return f"""
                QPushButton {{
                    background-color: {colors['primary']};
                    color: white;
                    border: none;
                    padding: 12px 24px;
                    border-radius: 8px;
                    font-size: 14px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: {colors['primary_hover']};
                }}
                QPushButton:pressed {{
                    background-color: {colors['primary_pressed']};
                }}
                QPushButton:disabled {{
                    background-color: {colors['border']};
                    color: {colors['text_tertiary']};
                }}
            """
        elif variant == 'secondary':
            return f"""
                QPushButton {{
                    background-color: {colors['surface']};
                    color: {colors['text_primary']};
                    border: 2px solid {colors['border']};
                    padding: 12px 24px;
                    border-radius: 8px;
                    font-size: 14px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: {colors['surface_hover']};
                    border-color: {colors['primary']};
                }}
            """
        elif variant == 'icon':
            return f"""
                QPushButton {{
                    background-color: transparent;
                    border: none;
                    padding: 8px;
                    border-radius: 6px;
                }}
                QPushButton:hover {{
                    background-color: {colors['surface_hover']};
                }}
            """
    
    def get_input_style(self):
        """Get input field stylesheet"""
        colors = self.get_colors()
        return f"""
            QLineEdit {{
                background-color: {colors['surface']};
                color: {colors['text_primary']};
                border: 2px solid {colors['border']};
                border-radius: 8px;
                padding: 12px 16px;
                font-size: 14px;
            }}
            QLineEdit:focus {{
                border-color: {colors['primary']};
            }}
            QLineEdit:hover {{
                border-color: {colors['border_hover']};
            }}
        """
    
    def get_card_style(self):
        """Get card/frame stylesheet"""
        colors = self.get_colors()
        return f"""
            QFrame {{
                background-color: {colors['surface']};
                border: 1px solid {colors['border']};
                border-radius: 12px;
                padding: 20px;
            }}
            QFrame:hover {{
                border-color: {colors['border_hover']};
            }}
        """
    
    def get_navbar_style(self):
        """Get navigation bar stylesheet"""
        colors = self.get_colors()
        return f"""
            QWidget {{
                background-color: {colors['surface']};
                border-bottom: 1px solid {colors['border']};
            }}
        """
    
    def get_scroll_area_style(self):
        """Get scroll area stylesheet"""
        colors = self.get_colors()
        return f"""
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
            QScrollBar:vertical {{
                border: none;
                background: {colors['surface']};
                width: 10px;
                border-radius: 5px;
            }}
            QScrollBar::handle:vertical {{
                background: {colors['border_hover']};
                border-radius: 5px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: {colors['text_tertiary']};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                border: none;
                background: none;
            }}
        """
    
    def get_tab_widget_style(self):
        """Get tab widget stylesheet"""
        colors = self.get_colors()
        return f"""
            QTabWidget::pane {{
                border: 1px solid {colors['border']};
                border-radius: 8px;
                background: {colors['surface']};
            }}
            QTabBar::tab {{
                background: {colors['background']};
                color: {colors['text_secondary']};
                padding: 12px 24px;
                margin-right: 4px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: 500;
            }}
            QTabBar::tab:selected {{
                background: {colors['surface']};
                color: {colors['primary']};
                font-weight: bold;
            }}
            QTabBar::tab:hover:!selected {{
                background: {colors['surface_hover']};
            }}
        """
    
    def get_matplotlib_style(self):
        """Get matplotlib chart styling parameters"""
        colors = self.get_colors()
        is_dark = self.current_theme == 'dark'
        
        return {
            'figure.facecolor': colors['surface'],
            'axes.facecolor': colors['surface'],
            'axes.edgecolor': colors['border'],
            'axes.labelcolor': colors['text_primary'],
            'text.color': colors['text_primary'],
            'xtick.color': colors['text_secondary'],
            'ytick.color': colors['text_secondary'],
            'grid.color': colors['border'],
            'grid.alpha': 0.3,
        }
    
    def get_chart_colors(self):
        """Get color palette for charts"""
        colors = self.get_colors()
        return [
            colors['chart_1'],
            colors['chart_2'],
            colors['chart_3'],
            colors['chart_4'],
            colors['chart_5'],
            colors['chart_6'],
        ]
