import sys
import random
import math
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QMessageBox, 
                             QVBoxLayout, QHBoxLayout, QPushButton, QGraphicsDropShadowEffect,
                             QFrame, QProgressBar)
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve, QTimer, QRect, QSequentialAnimationGroup, QParallelAnimationGroup
from PyQt5.QtGui import QCursor, QFont, QColor, QPalette, QLinearGradient, QPainter, QBrush


class AnimatedLabel(QLabel):
    def __init__(self, text, color_scheme="blue"):
        super().__init__(text)
        self.setText(text)
        self.color_scheme = color_scheme
        self.click_count = 0
        self.is_animated = False
        
        # Color schemes - optimized for computer vision (high contrast, distinct hues)
        self.colors = {
            "primary": {"normal": "#5B0E2D", "hover": "#470f27", "active": "#300a11"},
            "secondary": {"normal": "#34495e", "hover": "#455a6b", "active": "#607d8b"}
        }
        
        self.setup_style()
        self.setup_effects()
        self.setCursor(QCursor(Qt.PointingHandCursor))
        
        # Pulse animation timer
        self.pulse_timer = QTimer()
        self.pulse_timer.timeout.connect(self.pulse_animation)
        self.pulse_timer.start(3000 + random.randint(0, 2000))  # Random pulse timing

    def setup_style(self):
        colors = self.colors[self.color_scheme]
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 16px;
                color: white;
                padding: 15px 25px;
                border-radius: 15px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {colors["normal"]}, stop:1 {colors["hover"]});
                border: 2px solid transparent;
                font-weight: bold;
                margin: 5px;
            }}
            QLabel:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {colors["hover"]}, stop:1 {colors["active"]});
                border: 2px solid #ffffff;
            }}
        """)
        self.setFont(QFont('Segoe UI', 14, QFont.Bold))

    def setup_effects(self):
        # Drop shadow effect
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
        
        # Create multiple animation effects
        self.bounce_animation()
        self.color_flash_animation()
        
        # Reset animation state after completion
        QTimer.singleShot(800, lambda: setattr(self, 'is_animated', False))

    def bounce_animation(self):
        # Bounce effect
        self.bounce_anim = QSequentialAnimationGroup()
        
        # Shrink
        shrink = QPropertyAnimation(self, b"geometry")
        shrink.setDuration(100)
        shrink.setEasingCurve(QEasingCurve.OutQuad)
        current_geo = self.geometry()
        shrink.setStartValue(current_geo)
        shrink.setEndValue(current_geo.adjusted(5, 5, -5, -5))
        
        # Expand
        expand = QPropertyAnimation(self, b"geometry")
        expand.setDuration(150)
        expand.setEasingCurve(QEasingCurve.OutBounce)
        expand.setStartValue(current_geo.adjusted(5, 5, -5, -5))
        expand.setEndValue(current_geo.adjusted(-3, -3, 3, 3))
        
        # Return to normal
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
        # Temporary color change
        original_style = self.styleSheet()
        flash_style = original_style.replace(
            self.colors[self.color_scheme]["normal"], 
            "#ffffff"
        ).replace("color: white", "color: #2c3e50")
        
        self.setStyleSheet(flash_style)
        QTimer.singleShot(150, lambda: self.setStyleSheet(original_style))

    def pulse_animation(self):
        if not self.is_animated:
            current_geo = self.geometry()
            
            pulse = QSequentialAnimationGroup()
            
            # Pulse out
            out = QPropertyAnimation(self, b"geometry")
            out.setDuration(300)
            out.setEasingCurve(QEasingCurve.OutQuad)
            out.setStartValue(current_geo)
            out.setEndValue(current_geo.adjusted(-2, -2, 2, 2))
            
            # Pulse in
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
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #2c3e50;
                color: white; /* This sets the main QMessageBox color */
                font-size: 14px;
            }
            QMessageBox QLabel { /* Add this rule to explicitly target the message label */
                color: white;
            }
            QMessageBox QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                min-width: 80px;
            }
            QMessageBox QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        msg.exec_()


class StatsWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.total_clicks = 0
        self.setup_ui()
        
        # Update timer
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_stats)
        self.update_timer.start(1000)

    def setup_ui(self):
        self.setFrameStyle(QFrame.Box)
        self.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #34495e, stop:1 #2c3e50);
                border: 2px solid #3498db;
                border-radius: 10px;
                padding: 10px;
            }
            QLabel {
                color: white;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        
        layout = QVBoxLayout()
        
        self.clicks_label = QLabel("Total Clicks: 0")
        self.energy_label = QLabel("Energy Level:")
        
        self.energy_bar = QProgressBar()
        self.energy_bar.setMaximum(100)
        self.energy_bar.setValue(100)
        self.energy_bar.setStyleSheet("""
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
        """)
        
        layout.addWidget(self.clicks_label)
        layout.addWidget(self.energy_label)
        layout.addWidget(self.energy_bar)
        
        self.setLayout(layout)

    def update_clicks(self, count):
        self.total_clicks = count
        self.clicks_label.setText(f"Total Clicks: {count}")
        
        # Energy decreases with clicks but regenerates
        energy = max(20, 100 - (count * 2))
        self.energy_bar.setValue(energy)

    def update_stats(self):
        # Regenerate energy slowly
        current = self.energy_bar.value()
        if current < 100:
            self.energy_bar.setValue(min(100, current + 1))


class EnhancedMainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🔍 Computer Vision Interface")
        self.setGeometry(100, 100, 600, 500)
        self.total_clicks = 0
        
        # Set window properties
        self.setMinimumSize(500, 400)
        self.setup_ui()
        self.setup_background()

    def setup_background(self):
        # Gradient background - professional blue-gray theme
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #34495e, stop:0.5 #2c3e50, stop:1 #455a6b);
            }
        """)

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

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
        
        # Add glow effect to header
        glow = QGraphicsDropShadowEffect()
        glow.setBlurRadius(30)
        glow.setColor(QColor(255, 255, 255, 100))
        glow.setOffset(0, 0)
        header.setGraphicsEffect(glow)
        
        main_layout.addWidget(header)

        # Stats widget
        self.stats_widget = StatsWidget()
        main_layout.addWidget(self.stats_widget)

        # Labels section with different color schemes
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

        main_layout.addLayout(labels_section)

        # Enhanced button section
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        # Animated close button
        close_btn = QPushButton("🚪 EXIT")
        close_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #e74c3c, stop:1 #c0392b);
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #c0392b, stop:1 #a93226);
            }
            QPushButton:pressed {
                background: #922b21;
            }
        """)
        close_btn.clicked.connect(self.close)
        
        # Animated help button
        help_btn = QPushButton("💡 HELP")
        help_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #3498db, stop:1 #2980b9);
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2980b9, stop:1 #21618c);
            }
            QPushButton:pressed {
                background: #1f4e79;
            }
        """)
        help_btn.clicked.connect(self.show_enhanced_help)
        
        # Random action button
        random_btn = QPushButton("🎲 SURPRISE")
        random_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #34495e, stop:1 #2c3e50);
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #455a6b, stop:1 #34495e);
            }
        """)
        random_btn.clicked.connect(self.random_action)
        
        button_layout.addStretch()
        button_layout.addWidget(help_btn)
        button_layout.addWidget(random_btn)
        button_layout.addWidget(close_btn)
        
        main_layout.addLayout(button_layout)
        self.setLayout(main_layout)
        
        # Update stats periodically
        self.stats_timer = QTimer()
        self.stats_timer.timeout.connect(self.update_total_clicks)
        self.stats_timer.start(500)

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
        msg.setStyleSheet("""
            QMessageBox {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #2c3e50, stop:1 #34495e);
                color: white; /* Applies to the QMessageBox frame */
                font-size: 14px;
            }
            QMessageBox QLabel { /* Explicitly target the QLabel inside QMessageBox */
                color: white;
            }
            QMessageBox QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #3498db, stop:1 #2980b9);
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                min-width: 100px;
            }
            QMessageBox QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2980b9, stop:1 #21618c);
            }
        """)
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
        
        # Random label animation
        if self.labels:
            random_label = random.choice(self.labels)
            random_label.pulse_animation()
        
        msg = QMessageBox()
        msg.setWindowTitle("💻 System Update")
        msg.setText(random.choice(actions))
        msg.setStyleSheet("""
            QMessageBox {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #34495e, stop:1 #2c3e50);
                color: white; /* Applies to the QMessageBox frame */
                font-size: 16px;
                font-weight: bold;
            }
            QMessageBox QLabel { /* Explicitly target the QLabel inside QMessageBox */
                color: white;
            }
            QMessageBox QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #3498db, stop:1 #2980b9);
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
        """)
        msg.exec_()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set application icon and properties
    app.setApplicationName("Ultimate Interactive Experience")
    app.setApplicationVersion("2.0")
    
    window = EnhancedMainWindow()
    window.show()
    
    sys.exit(app.exec_())