import random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QMessageBox, QVBoxLayout, QHBoxLayout,
    QPushButton, QGraphicsDropShadowEffect, QFrame, QProgressBar, QToolButton, # QToolButton added for CollapsibleSection
    QSizePolicy, QSlider # Added QSlider as it's mentioned in main_window.py changes as a placeholder
)
from PyQt5.QtCore import (
    Qt, QPropertyAnimation, QEasingCurve, QTimer, QRect, QMimeData, QPoint,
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
        # The actual styling for color_scheme properties is handled in the main stylesheet.
        # This function overrides it for a quick flash.
        self.setStyleSheet("""
            AnimatedLabel {
                background-color: #ffffff;
                color: #2c3e50;
            }
        """)
        # After a short delay, clear the inline stylesheet to revert to the main stylesheet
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
            
        msg = QMessageBox(self.parentWidget()) # Use parentWidget for QMessageBox to ensure correct parenting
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


class CollapsibleSection(QWidget):
    """
    A collapsible section widget that includes a header (QToolButton)
    and a content area (QWidget) that can be expanded or collapsed.
    """
    def __init__(self, title="Section", content_layout=None, color_scheme="primary", parent=None):
        super().__init__(parent)
        self.toggle_animation = QPropertyAnimation()
        self.content_collapsed_height = 0 # Will be calculated once content is set

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self._build_header(title, color_scheme)
        self._build_content(content_layout)

        # Connect header button to toggle function
        self.toggle_button.clicked.connect(self.toggle_content)
        self.set_collapsed(True) # Start collapsed by default

    def _build_header(self, title, color_scheme):
        """
        Builds the header section with a QToolButton.
        """
        self.header_frame = QFrame(self)
        self.header_frame.setProperty("color_scheme", color_scheme)
        self.header_frame.setObjectName("CollapsibleSectionHeader") # For stylesheet targeting
        header_layout = QHBoxLayout(self.header_frame)
        header_layout.setContentsMargins(5, 5, 5, 5)

        self.toggle_button = QToolButton(self.header_frame)
        self.toggle_button.setText(title)
        self.toggle_button.setFont(QFont('Segoe UI', 12, QFont.Bold))
        self.toggle_button.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.toggle_button.setArrowType(Qt.RightArrow)
        self.toggle_button.setStyleSheet("QToolButton { border: none; }") # Remove button border
        self.toggle_button.setCursor(QCursor(Qt.PointingHandCursor))

        header_layout.addWidget(self.toggle_button)
        header_layout.addStretch()

        self.main_layout.addWidget(self.header_frame)

    def _build_content(self, content_layout):
        """
        Builds the content section.
        """
        self.content_area = QWidget(self)
        self.content_area.setLayout(content_layout) # Assign the provided content layout
        self.content_area.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.content_area.setObjectName("CollapsibleSectionContent") # For stylesheet targeting

        self.main_layout.addWidget(self.content_area)

    def set_collapsed(self, collapsed):
        """
        Sets the collapsed state of the section.
        """
        self.content_area.setVisible(not collapsed)
        if collapsed:
            self.toggle_button.setArrowType(Qt.RightArrow)
            self.content_area.setFixedHeight(0) # Hide content when collapsed
        else:
            self.toggle_button.setArrowType(Qt.DownArrow)
            self.content_area.setFixedHeight(self.content_area.sizeHint().height()) # Restore content height

    def toggle_content(self):
        """
        Toggles the visibility of the content area with an animation.
        """
        start_height = self.content_area.height()
        target_height = 0

        if self.content_area.height() == 0:  # If currently collapsed, expand
            target_height = self.content_area.sizeHint().height()
            self.toggle_button.setArrowType(Qt.DownArrow)
        else:  # If currently expanded, collapse
            self.toggle_button.setArrowType(Qt.RightArrow)

        self.toggle_animation = QPropertyAnimation(self.content_area, b"maximumHeight")
        self.toggle_animation.setDuration(300)
        self.toggle_animation.setStartValue(start_height)
        self.toggle_animation.setEndValue(target_height)
        self.toggle_animation.setEasingCurve(QEasingCurve.InOutQuad)
        self.toggle_animation.finished.connect(lambda: self.content_area.setVisible(target_height > 0)) # Hide only after animation
        self.toggle_animation.start()

    def setDisabled(self, disabled):
        """
        Overrides setDisabled to disable both the header and content.
        """
        super().setDisabled(disabled)
        # You might want to visually indicate disabled state, e.g.,
        if disabled:
            self.setProperty("is_disabled", "true")
        else:
            self.setProperty("is_disabled", "false")
        self.style().unpolish(self)
        self.style().polish(self)
        # Also disable interaction on the toggle button
        self.toggle_button.setDisabled(disabled)