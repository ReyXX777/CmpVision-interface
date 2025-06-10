import sys
import random
import math
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QMessageBox, QVBoxLayout, QHBoxLayout,
    QPushButton, QGraphicsDropShadowEffect, QFrame, QProgressBar, QComboBox,
    QCheckBox, QGroupBox, QRadioButton, QLineEdit, QDateTimeEdit, QSpinBox,
    QSlider, QScrollBar, QTabWidget, QTextEdit, QTableWidget, QStyleFactory,
    QGridLayout, QSizePolicy
)
from PyQt5.QtCore import (
    Qt, QPropertyAnimation, QEasingCurve, QTimer, QRect,
    QSequentialAnimationGroup, QParallelAnimationGroup, QDateTime
)
from PyQt5.QtGui import QCursor, QFont, QColor, QPalette, QLinearGradient, QPainter, QBrush


# --- Global Stylesheet Definition (Inspired by WidgetGallery's approach) ---
# This makes it easier to manage overall application theme
GLOBAL_STYLESHEET = """
    QWidget {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #34495e, stop:0.5 #2c3e50, stop:1 #455a6b);
        color: white; /* Default text color for many widgets */
        font-family: 'Segoe UI', sans-serif;
    }

    QLabel {
        color: white;
    }

    /* Styles for AnimatedLabel (your custom labels) */
    AnimatedLabel {
        font-size: 16px;
        color: white;
        padding: 15px 25px;
        border-radius: 15px;
        border: 2px solid transparent;
        font-weight: bold;
        margin: 5px;
    }
    AnimatedLabel[color_scheme="primary"] {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #5B0E2D, stop:1 #470f27);
    }
    AnimatedLabel[color_scheme="primary"]:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #470f27, stop:1 #300a11);
        border: 2px solid #ffffff;
    }
    AnimatedLabel[color_scheme="secondary"] {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #34495e, stop:1 #455a6b);
    }
    AnimatedLabel[color_scheme="secondary"]:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #455a6b, stop:1 #607d8b);
        border: 2px solid #ffffff;
    }


    /* Styles for QPushButton */
    QPushButton {
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 8px;
        font-size: 16px;
        font-weight: bold;
        min-width: 100px; /* Ensure consistent button size */
    }
    QPushButton#ExitButton { /* Specific ID for Exit button */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #e74c3c, stop:1 #c0392b);
    }
    QPushButton#ExitButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #c0392b, stop:1 #a93226);
    }
    QPushButton#ExitButton:pressed {
        background: #922b21;
    }
    QPushButton#HelpButton { /* Specific ID for Help button */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #3498db, stop:1 #2980b9);
    }
    QPushButton#HelpButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #2980b9, stop:1 #21618c);
    }
    QPushButton#HelpButton:pressed {
        background: #1f4e79;
    }
    QPushButton#RandomButton { /* Specific ID for Random button */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #34495e, stop:1 #2c3e50);
    }
    QPushButton#RandomButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #455a6b, stop:1 #34495e);
    }

    /* Styles for QMessageBox */
    QMessageBox {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #2c3e50, stop:1 #34495e);
        color: white; /* Applies to the QMessageBox frame, title bar (if customizable) */
        font-size: 14px;
    }
    QMessageBox QLabel { /* Crucial for message text color */
        color: white;
    }
    QMessageBox QPushButton { /* Buttons inside message boxes */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #3498db, stop:1 #2980b9);
        color: white;
        border: none;
        padding: 8px 16px;
        border-radius: 4px;
        min-width: 80px;
        font-weight: normal; /* Override bold from general QPushButton */
    }
    QMessageBox QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #2980b9, stop:1 #21618c);
    }

    /* Styles for QFrame (used by StatsWidget) */
    QFrame {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #34495e, stop:1 #2c3e50);
        border: 2px solid #3498db;
        border-radius: 10px;
        padding: 10px;
    }

    /* Styles for QProgressBar */
    QProgressBar {
        border: 2px solid #3498db;
        border-radius: 5px;
        text-align: center;
        color: white;
        font-weight: bold;
    }
    QProgressBar::chunk {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #2ecc71, stop:0.5 #f39c12, stop:1 #e74c3c);
        border-radius: 3px;
    }

    /* Styles for QGroupBox and its internal widgets (inspired by WidgetGallery) */
    QGroupBox {
        background-color: rgba(0, 0, 0, 50); /* Semi-transparent background */
        border: 1px solid #3498db;
        border-radius: 8px;
        margin-top: 1em; /* Space for the title */
        font-weight: bold;
        color: #ADD8E6; /* Light blue for group box title */
    }
    QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top center; /* Position title at top center */
        padding: 0 3px;
        background-color: #2c3e50; /* Match main background for title area */
        border-radius: 4px;
    }
    QGroupBox QLabel, QGroupBox QRadioButton, QGroupBox QCheckBox,
    QGroupBox QLineEdit, QGroupBox QSpinBox, QGroupBox QDateTimeEdit,
    QGroupBox QSlider, QGroupBox QScrollBar, QGroupBox QDial,
    QGroupBox QTableWidget, QGroupBox QTextEdit {
        color: white; /* Ensure all children have white text */
    }
    QGroupBox QLineEdit, QGroupBox QSpinBox, QGroupBox QDateTimeEdit,
    QGroupBox QComboBox {
        background-color: #3f5168; /* Darker input fields */
        border: 1px solid #3498db;
        border-radius: 4px;
        padding: 3px;
    }
    QGroupBox QPushButton { /* Buttons inside group boxes */
        background-color: #3498db;
        color: white;
        border: none;
        padding: 6px 12px;
        border-radius: 4px;
        font-size: 14px;
        font-weight: normal;
    }
    QGroupBox QPushButton:hover {
        background-color: #2980b9;
    }

    /* Styles for QTabWidget */
    QTabWidget::pane { /* The tab widget frame */
        border: 1px solid #3498db;
        background-color: rgba(0, 0, 0, 50);
        border-radius: 8px;
    }
    QTabBar::tab {
        background: #34495e; /* Tab background */
        border: 1px solid #3498db;
        border-bottom-color: #34495e; /* Same as pane color */
        border-top-left-radius: 4px;
        border-top-right-radius: 4px;
        min-width: 8ex;
        padding: 8px;
        color: white;
    }
    QTabBar::tab:selected {
        background: #2c3e50; /* Selected tab background */
        border-bottom-color: #2c3e50; /* Same as pane color */
        font-weight: bold;
    }
    QTabBar::tab:hover {
        background: #455a6b;
    }
"""

class AnimatedLabel(QLabel):
    # Added a property for stylesheet to target specific instances
    def __init__(self, text, color_scheme="primary"):
        super().__init__(text)
        self.setText(text)
        self.setProperty("color_scheme", color_scheme) # Set dynamic property
        self.click_count = 0
        self.is_animated = False
        
        self.setFont(QFont('Segoe UI', 14, QFont.Bold))
        self.setup_effects()
        self.setCursor(QCursor(Qt.PointingHandCursor))
        
        self.pulse_timer = QTimer()
        self.pulse_timer.timeout.connect(self.pulse_animation)
        self.pulse_timer.start(3000 + random.randint(0, 2000))

    def setup_effects(self):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setOffset(0, 5)
        self.setGraphicsEffect(shadow)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton and not self.is_animated:
            self.click_count += 1
            self.animate_click()
            self.show_dynamic_message()

    def animate_click(self):
        self.is_animated = True
        
        self.bounce_animation()
        self.color_flash_animation() # This will now use global styles
        
        QTimer.singleShot(800, lambda: setattr(self, 'is_animated', False))

    def bounce_animation(self):
        self.bounce_anim = QSequentialAnimationGroup()
        
        shrink = QPropertyAnimation(self, b"geometry")
        shrink.setDuration(100)
        shrink.setEasingCurve(QEasingCurve.OutQuad)
        current_geo = self.geometry()
        shrink.setStartValue(current_geo)
        shrink.setEndValue(current_geo.adjusted(5, 5, -5, -5))
        
        expand = QPropertyAnimation(self, b"geometry")
        expand.setDuration(150)
        expand.setEasingCurve(QEasingCurve.OutBounce)
        expand.setStartValue(current_geo.adjusted(5, 5, -5, -5))
        expand.setEndValue(current_geo.adjusted(-3, -3, 3, 3))
        
        normalize = QPropertyAnimation(self, b"geometry")
        normalize.setDuration(200)
        normalize.setEasingCurve(QEasingCurve.OutElastic)
        normalize.setStartValue(current_geo.adjusted(-3, -3, 3, 3))
        normalize.setEndValue(current_geo)
        
        self.bounce_anim.addAnimation(shrink)
        self.bounce_anim.addAnimation(expand)
        self.bounce_anim.addAnimation(normalize)
        self.bounce_anim.start()

    def color_flash_animation(self):
        # Flash by temporarily setting a different background and text color
        original_bg = self.property("color_scheme")
        
        # Temporarily apply a flash style using dynamic properties if available
        # Or, manually set a quick flash effect
        self.setStyleSheet("""
            AnimatedLabel {
                background-color: #ffffff;
                color: #2c3e50;
            }
        """)
        QTimer.singleShot(150, lambda: self.setStyleSheet("")) # Clear temporary style

    def pulse_animation(self):
        if not self.is_animated:
            current_geo = self.geometry()
            
            pulse = QSequentialAnimationGroup()
            
            out = QPropertyAnimation(self, b"geometry")
            out.setDuration(300)
            out.setEasingCurve(QEasingCurve.OutQuad)
            out.setStartValue(current_geo)
            out.setEndValue(current_geo.adjusted(-2, -2, 2, 2))
            
            inn = QPropertyAnimation(self, b"geometry")
            inn.setDuration(300)
            inn.setEasingCurve(QEasingCurve.InQuad)
            inn.setStartValue(current_geo.adjusted(-2, -2, 2, 2))
            inn.setEndValue(current_geo)
            
            pulse.addAnimation(out)
            pulse.addAnimation(inn)
            pulse.start()

    def show_dynamic_message(self):
        messages = [
            f"🎯 Analysis complete! Run #{self.click_count}",
            f"📊 Processing successful! ({self.click_count} operations)",
            f"🔍 Detection accuracy: {min(95 + self.click_count, 99)}%",
            f"⚙️ System optimized! Cycle: {self.click_count}",
            f"💻 CV pipeline active! Count: {self.click_count}"
        ]
        
        if self.click_count >= 10:
            messages.append(f"🏆 EXPERT OPERATOR! {self.click_count} operations!")
        
        msg = QMessageBox()
        msg.setWindowTitle("Dynamic Response")
        msg.setText(random.choice(messages))
        # Stylesheet is now applied globally for QMessageBox, so no need here.
        # msg.setStyleSheet(...)
        msg.exec_()


class StatsWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.total_clicks = 0
        self.setup_ui()
        
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_stats)
        self.update_timer.start(1000)

    def setup_ui(self):
        self.setFrameStyle(QFrame.Box)
        # Stylesheet moved to GLOBAL_STYLESHEET
        # self.setStyleSheet(...)
        
        layout = QVBoxLayout()
        
        self.clicks_label = QLabel("Total Clicks: 0")
        self.energy_label = QLabel("Energy Level:")
        
        self.energy_bar = QProgressBar()
        self.energy_bar.setMaximum(100)
        self.energy_bar.setValue(100)
        # Stylesheet moved to GLOBAL_STYLESHEET
        # self.energy_bar.setStyleSheet(...)
        
        layout.addWidget(self.clicks_label)
        layout.addWidget(self.energy_label)
        layout.addWidget(self.energy_bar)
        
        self.setLayout(layout)

    def update_clicks(self, count):
        self.total_clicks = count
        self.clicks_label.setText(f"Total Clicks: {count}")
        
        energy = max(20, 100 - (count * 2))
        self.energy_bar.setValue(energy)

    def update_stats(self):
        current = self.energy_bar.value()
        if current < 100:
            self.energy_bar.setValue(min(100, current + 1))


class EnhancedMainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🔍 Computer Vision Interface")
        self.setGeometry(100, 100, 800, 600) # Increased size
        self.total_clicks = 0
        
        self.setMinimumSize(600, 500) # Adjusted minimum size
        self.setup_ui()
        
        # Store original palette to revert if needed
        self.original_palette = QApplication.palette()

        # Set initial style
        self.change_style('Fusion') # Using 'Fusion' for a modern look by default

    def change_style(self, style_name):
        QApplication.setStyle(QStyleFactory.create(style_name))
        # When changing style, reset palette to standard for that style
        QApplication.setPalette(QApplication.style().standardPalette())
        # Apply global stylesheet over the standard palette
        QApplication.instance().setStyleSheet(GLOBAL_STYLESHEET)


    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # Style selection (from WidgetGallery example)
        style_control_layout = QHBoxLayout()
        style_label = QLabel("&Application Style:")
        self.style_combo_box = QComboBox()
        self.style_combo_box.addItems(QStyleFactory.keys())
        self.style_combo_box.activated[str].connect(self.change_style)
        style_label.setBuddy(self.style_combo_box)

        self.disable_widgets_checkbox = QCheckBox("&Disable All Widgets")
        self.disable_widgets_checkbox.toggled.connect(self.toggle_all_widgets_disabled)
        
        style_control_layout.addWidget(style_label)
        style_control_layout.addWidget(self.style_combo_box)
        style_control_layout.addStretch(1)
        style_control_layout.addWidget(self.disable_widgets_checkbox)
        
        main_layout.addLayout(style_control_layout)

        # Animated header
        header = QLabel("🔍 COMPUTER VISION INTERFACE")
        header.setStyleSheet("""
            font-size: 28px;
            color: white;
            font-weight: bold;
            padding: 20px;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 rgba(52, 152, 219, 0.3), stop:1 rgba(41, 128, 185, 0.3));
            border-radius: 15px;
            border: 2px solid rgba(255,255,255,0.3);
        """)
        header.setAlignment(Qt.AlignCenter)
        
        glow = QGraphicsDropShadowEffect()
        glow.setBlurRadius(30)
        glow.setColor(QColor(255, 255, 255, 100))
        glow.setOffset(0, 0)
        header.setGraphicsEffect(glow)
        
        main_layout.addWidget(header)

        # Main content area with Grid Layout to integrate more components
        content_layout = QGridLayout()
        content_layout.setSpacing(15)

        # Stats widget (Left side, row 0)
        self.stats_widget = StatsWidget()
        content_layout.addWidget(self.stats_widget, 0, 0, 1, 1)

        # New: Right Top GroupBox for standard controls (inspired by WidgetGallery)
        self.standard_controls_group = self.create_standard_controls_group()
        content_layout.addWidget(self.standard_controls_group, 0, 1, 1, 1) # row 0, col 1

        # Labels section (Left side, row 1)
        labels_section = QVBoxLayout()
        labels_section.setSpacing(15)
        
        labels_data = [
            ("🎯 PRIMARY DETECTION", "primary"),
            ("📊 DATA ANALYSIS", "secondary"), 
            ("⚙️ VISION SETTINGS", "primary"),
            ("📈 PERFORMANCE METRICS", "secondary")
        ]
        
        self.labels = []
        for text, color in labels_data:
            label = AnimatedLabel(text, color)
            self.labels.append(label)
            labels_section.addWidget(label)
        
        content_layout.addLayout(labels_section, 1, 0, 1, 1) # row 1, col 0

        # New: Right Bottom Tab Widget (inspired by WidgetGallery)
        self.data_view_tab_widget = self.create_data_view_tab_widget()
        content_layout.addWidget(self.data_view_tab_widget, 1, 1, 1, 1) # row 1, col 1

        main_layout.addLayout(content_layout) # Add the grid layout to main layout

        # Enhanced button section
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        close_btn = QPushButton("🚪 EXIT")
        close_btn.setObjectName("ExitButton") # Set object name for styling
        close_btn.clicked.connect(self.close)
        
        help_btn = QPushButton("💡 HELP")
        help_btn.setObjectName("HelpButton") # Set object name for styling
        help_btn.clicked.connect(self.show_enhanced_help)
        
        random_btn = QPushButton("🎲 SURPRISE")
        random_btn.setObjectName("RandomButton") # Set object name for styling
        random_btn.clicked.connect(self.random_action)
        
        button_layout.addStretch()
        button_layout.addWidget(help_btn)
        button_layout.addWidget(random_btn)
        button_layout.addWidget(close_btn)
        
        main_layout.addLayout(button_layout)
        self.setLayout(main_layout)
        
        self.stats_timer = QTimer()
        self.stats_timer.timeout.connect(self.update_total_clicks)
        self.stats_timer.start(500)

    def toggle_all_widgets_disabled(self, checked):
        # Disable/enable main content areas based on checkbox
        self.stats_widget.setDisabled(checked)
        self.standard_controls_group.setDisabled(checked)
        self.data_view_tab_widget.setDisabled(checked)
        for label in self.labels:
            label.setDisabled(checked)
        # Note: Buttons are separate, so you might need to disable them too if desired
        # self.findChild(QPushButton, "ExitButton").setDisabled(checked) etc.


    def create_standard_controls_group(self):
        group_box = QGroupBox("Configuration Controls")
        
        layout = QVBoxLayout()
        
        radio1 = QRadioButton("Enable Feature A")
        radio2 = QRadioButton("Enable Feature B")
        radio3 = QRadioButton("Enable Feature C")
        radio1.setChecked(True)

        checkbox_tristate = QCheckBox("Advanced Mode")
        checkbox_tristate.setTristate(True)
        checkbox_tristate.setCheckState(Qt.PartiallyChecked)
        
        layout.addWidget(radio1)
        layout.addWidget(radio2)
        layout.addWidget(radio3)
        layout.addWidget(checkbox_tristate)
        layout.addStretch(1) # Pushes widgets to top
        group_box.setLayout(layout)
        return group_box

    def create_data_view_tab_widget(self):
        tab_widget = QTabWidget()
        tab_widget.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Ignored)

        # Tab 1: System Log (TextEdit)
        tab1 = QWidget()
        tab1_layout = QVBoxLayout()
        log_text_edit = QTextEdit()
        log_text_edit.setPlainText("System Boot Log...\n"
                                   "Loading modules...\n"
                                   "Network initialized...\n"
                                   "Vision pipeline ready.\n"
                                   "Waiting for input...\n")
        log_text_edit.setReadOnly(True) # Make it read-only
        tab1_layout.addWidget(log_text_edit)
        tab1.setLayout(tab1_layout)
        tab_widget.addTab(tab1, "&System Log")

        # Tab 2: Parameters Table (TableWidget)
        tab2 = QWidget()
        tab2_layout = QVBoxLayout()
        param_table = QTableWidget(5, 2)
        param_table.setHorizontalHeaderLabels(["Parameter", "Value"])
        param_table.setItem(0, 0, QTableWidgetItem("Brightness"))
        param_table.setItem(0, 1, QTableWidgetItem("0.8"))
        param_table.setItem(1, 0, QTableWidgetItem("Contrast"))
        param_table.setItem(1, 1, QTableWidgetItem("1.2"))
        param_table.setItem(2, 0, QTableWidgetItem("Gain"))
        param_table.setItem(2, 1, QTableWidgetItem("50"))
        # You can add more rows as needed
        tab2_layout.addWidget(param_table)
        tab2.setLayout(tab2_layout)
        tab_widget.addTab(tab2, "&Parameters")

        return tab_widget


    def update_total_clicks(self):
        total = sum(label.click_count for label in self.labels)
        if total != self.total_clicks:
            self.total_clicks = total
            self.stats_widget.update_clicks(total)

    def show_enhanced_help(self):
        help_text = """
        🔍 COMPUTER VISION INTERFACE
        
        🎯 Click any detection label to trigger analysis
        📊 Monitor real-time performance metrics
        ⚙️ Configure vision settings and parameters
        📈 Track processing statistics and accuracy
        
        Features:
        • Dynamic visual feedback system
        • Real-time performance monitoring
        • Professional CV-themed interface
        • Interactive component testing
        • Clean, high-contrast design
        
        Perfect for computer vision applications! 🚀
        """
        
        msg = QMessageBox()
        msg.setWindowTitle("🔍 Interface Guide")
        msg.setText(help_text)
        # Stylesheet is applied globally
        msg.exec_()

    def random_action(self):
        actions = [
            "🎯 Detection algorithm optimized!",
            "📊 Analysis complete - 98% accuracy!",
            "⚙️ Vision parameters updated!",
            "📈 Performance metrics logged!",
            "🔍 Computer vision model trained!",
            "💻 Processing pipeline ready!",
            "🚀 Real-time detection enabled!",
            "✅ System calibration successful!"
        ]
        
        if self.labels:
            random_label = random.choice(self.labels)
            random_label.pulse_animation()
        
        msg = QMessageBox()
        msg.setWindowTitle("💻 System Update")
        msg.setText(random.choice(actions))
        # Stylesheet is applied globally
        msg.exec_()


if __name__ == "__main__":
    from PyQt5.QtWidgets import QTableWidgetItem # Import here for QTableWidgetItem
    app = QApplication(sys.argv)
    
    app.setApplicationName("Ultimate Interactive Experience")
    app.setApplicationVersion("3.0") # Updated version
    
    window = EnhancedMainWindow()
    window.show()
    
    sys.exit(app.exec_())