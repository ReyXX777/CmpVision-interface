import random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QMessageBox, QVBoxLayout, QHBoxLayout,
    QPushButton, QGraphicsDropShadowEffect, QFrame, QProgressBar
)
from PyQt5.QtCore import (
    Qt, QPropertyAnimation, QEasingCurve, QTimer, QRect, QMimeData, QPoint, # Added QPoint here
    QSequentialAnimationGroup, QParallelAnimationGroup
)
from PyQt5.QtGui import QCursor, QFont, QColor, QPalette, QDrag


class AnimatedLabel(QLabel):
    """
    A custom QLabel that provides animated visual feedback on clicks
    and includes a pulsing animation.
    It can be styled using dynamic properties like 'color_scheme'.
    """
    def __init__(self, text, color_scheme="primary", parent=None):
        super().__init__(text, parent)
        self.setText(text)
        self.setProperty("color_scheme", color_scheme)
        self.click_count = 0
        self.is_animated = False
        
        self.setFont(QFont('Segoe UI', 14, QFont.Bold))
        self.setup_effects()
        self.setCursor(QCursor(Qt.PointingHandCursor))
        
        self.pulse_timer = QTimer(self)
        self.pulse_timer.timeout.connect(self.pulse_animation)
        self.pulse_timer.start(3000 + random.randint(0, 2000))

    def setup_effects(self):
        """
        Applies a drop shadow effect to the label for a modern look.
        """
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setOffset(0, 5)
        self.setGraphicsEffect(shadow)

    def mousePressEvent(self, event):
        """
        Handles mouse press events for the label.
        Triggers click animations and a dynamic message on left-click.
        """
        if event.button() == Qt.LeftButton and not self.is_animated:
            self.click_count += 1
            self.animate_click()
            self.show_dynamic_message()

    def animate_click(self):
        """
        Orchestrates a sequence of animations (bounce and color flash)
        when the label is clicked.
        """
        self.is_animated = True
        
        self.bounce_animation()
        self.color_flash_animation()
        
        QTimer.singleShot(800, lambda: setattr(self, 'is_animated', False))

    def bounce_animation(self):
        """
        Creates a sequential animation group for a 'bounce' effect.
        """
        self.bounce_anim = QSequentialAnimationGroup(self)
        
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
        """
        Temporarily changes the label's background and text color to white/dark
        to create a quick 'flash' effect.
        """
        self.setStyleSheet("""
            AnimatedLabel {
                background-color: #ffffff;
                color: #2c3e50;
            }
        """)
        QTimer.singleShot(150, lambda: self.setStyleSheet(""))

    def pulse_animation(self):
        """
        Creates a subtle periodic 'pulse' animation if the label is not
        currently engaged in a click animation.
        """
        if not self.is_animated:
            current_geo = self.geometry()
            
            pulse = QSequentialAnimationGroup(self)
            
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
        """
        Displays a QMessageBox with a dynamic message based on the click count.
        """
        messages = [
            f"🎯 Analysis complete! Run #{self.click_count}",
            f"📊 Processing successful! ({self.click_count} operations)",
            f"🔍 Detection accuracy: {min(95 + self.click_count, 99)}%",
            f"⚙️ System optimized! Cycle: {self.click_count}",
            f"💻 CV pipeline active! Count: {self.click_count}"
        ]
        
        if self.click_count >= 10:
            messages.append(f"🏆 EXPERT OPERATOR! {self.click_count} operations!")
            
        msg = QMessageBox(self)
        msg.setWindowTitle("Dynamic Response")
        msg.setText(random.choice(messages))
        msg.exec_()


class StatsWidget(QFrame):
    """
    A widget intended to display application statistics.
    Currently, it serves as a placeholder frame.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """
        Sets up the layout and widgets for the StatsWidget.
        It's currently an empty frame as per the request.
        """
        self.setFrameStyle(QFrame.Box)
        layout = QVBoxLayout(self)
        # All widgets related to clicks and energy level are removed.
        # This leaves the StatsWidget as an empty QFrame.
        # You can add new content here if desired.


class DraggableControlItem(QFrame):
    """
    A custom QFrame that wraps another QWidget (e.g., QRadioButton, QCheckBox)
    and makes itself draggable.
    """
    def __init__(self, child_widget, item_id, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.NoFrame) # No frame for the wrapper itself
        self.setContentsMargins(0, 0, 0, 0)
        self.setCursor(Qt.OpenHandCursor) # Indicate draggable
        self.item_id = item_id # Unique ID for this draggable item

        layout = QHBoxLayout(self) # Use QHBoxLayout for internal widget
        layout.setContentsMargins(5, 5, 5, 5)
        layout.addWidget(child_widget)
        layout.addStretch() # Push child widget to the left
        
        # Store a reference to the child widget if needed later (e.g., to access its state)
        self.child_widget = child_widget

        self.drag_start_position = QPoint() # To store mouse position on press

        # Add a property for styling when dragging
        self.setProperty("is_dragging_item", "false")

    def mousePressEvent(self, event):
        """
        Records the mouse press position to initiate a drag.
        """
        if event.button() == Qt.LeftButton:
            self.drag_start_position = event.pos()
            event.accept()

    def mouseMoveEvent(self, event):
        """
        Initiates a drag operation if the mouse moves beyond a certain threshold.
        """
        if not (event.buttons() & Qt.LeftButton):
            return
        # Calculate Manhattan length (absolute difference in x and y coordinates)
        if (event.pos() - self.drag_start_position).manhattanLength() \
                < QApplication.startDragDistance():
            return

        self.startDrag()
        event.accept()

    def startDrag(self):
        """
        Performs the actual drag operation.
        """
        drag = QDrag(self)
        mime_data = QMimeData()
        # Store the item's ID in the MIME data
        mime_data.setText(self.item_id)
        drag.setMimeData(mime_data)

        # Create a pixmap of the widget to use as the drag image
        pixmap = self.grab()
        drag.setPixmap(pixmap)
        drag.setHotSpot(self.drag_start_position)

        # Set property for styling during drag
        self.setProperty("is_dragging_item", "true")
        self.style().unpolish(self) # Unpolish and polish to reapply stylesheet
        self.style().polish(self)

        # Execute the drag operation (Qt.MoveAction means the original will be removed)
        drag.exec_(Qt.MoveAction)

        # Reset property after drag is complete
        self.setProperty("is_dragging_item", "false")
        self.style().unpolish(self)
        self.style().polish(self)

