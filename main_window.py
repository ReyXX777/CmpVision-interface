import random
import math
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QMessageBox, QVBoxLayout, QHBoxLayout,
    QPushButton, QGraphicsDropShadowEffect, QFrame, QProgressBar, QComboBox,
    QCheckBox, QGroupBox, QRadioButton, QLineEdit, QDateTimeEdit, QSpinBox,
    QSlider, QScrollBar, QTabWidget, QTextEdit, QTableWidget, QStyleFactory,
    QGridLayout, QSizePolicy, QToolButton, QScrollArea
)
from PyQt5.QtCore import (
    Qt, QPropertyAnimation, QEasingCurve, QTimer, QRect, QPoint, QMimeData,
    QSequentialAnimationGroup, QParallelAnimationGroup, QDateTime
)
from PyQt5.QtGui import QCursor, QFont, QColor, QPalette, QDrag, QIcon

from PyQt5.QtWidgets import QTableWidgetItem

# Import custom UI elements from the ui_elements module
# IMPORTANT: Ensure CollapsibleSection is imported from ui_elements
from ui_elements import AnimatedLabel, StatsWidget, DraggableControlItem, CollapsibleSection 

# Import GLOBAL_STYLESHEET from the styles module
from styles import GLOBAL_STYLESHEET


class EnhancedMainWindow(QWidget):
    """
    The main application window for the Computer Vision Interface.
    Manages the overall layout, integrates various widgets, and handles
    application-level logic and interactions.
    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🔍 Computer Vision Interface")
        self.setGeometry(100, 100, 800, 600)
        
        self.setMinimumSize(600, 500)
        
        # Initialize list to keep track of collapsible sections
        self.collapsible_sections = [] 
        
        self.setup_ui()
        
        self.original_palette = self.palette()

    def _change_app_style(self, style_name):
        """
        Changes the global application style and reapplies the stylesheet.
        This method is connected to the style selection ComboBox.
        """
        QApplication.setStyle(QStyleFactory.create(style_name))
        QApplication.setPalette(QApplication.style().standardPalette())
        
        # Ensure the global stylesheet is reapplied after style change
        QApplication.instance().setStyleSheet(GLOBAL_STYLESHEET)


    def setup_ui(self):
        """
        Lays out all the widgets in the main window.
        Organizes components into vertical, horizontal, and grid layouts.
        """
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # --- Style Control Section ---
        style_control_layout = QHBoxLayout()
        style_label = QLabel("&Application Style:", self)
        
        self.style_combo_box = QComboBox(self)
        self.style_combo_box.addItems(QStyleFactory.keys())
        self.style_combo_box.activated[str].connect(self._change_app_style)
        style_label.setBuddy(self.style_combo_box)

        self.disable_widgets_checkbox = QCheckBox("&Disable All Widgets", self)
        self.disable_widgets_checkbox.toggled.connect(self.toggle_all_widgets_disabled)
        
        style_control_layout.addWidget(style_label)
        style_control_layout.addWidget(self.style_combo_box)
        style_control_layout.addStretch(1)
        style_control_layout.addWidget(self.disable_widgets_checkbox)
        
        main_layout.addLayout(style_control_layout)

        # --- Animated Header ---
        header = QLabel("🔍 COMPUTER VISION INTERFACE", self)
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
        
        glow = QGraphicsDropShadowEffect(self)
        glow.setBlurRadius(30)
        glow.setColor(QColor(255, 255, 255, 100))
        glow.setOffset(0, 0)
        header.setGraphicsEffect(glow)
        
        main_layout.addWidget(header)

        # --- Main Content Area (Grid Layout) ---
        content_layout = QGridLayout()
        content_layout.setSpacing(15)

        # Top-Left: Stats Widget (now an empty frame)
        self.stats_widget = StatsWidget(self)
        content_layout.addWidget(self.stats_widget, 0, 0, 1, 1)

        # Top-Right: Standard Controls GroupBox (now draggable)
        self.standard_controls_group = self._create_standard_controls_group()
        content_layout.addWidget(self.standard_controls_group, 0, 1, 1, 1)

        # Bottom-Left: Collapsible Sections for Animated Labels
        labels_container_layout = QVBoxLayout()
        labels_container_layout.setSpacing(10) # Spacing between collapsible sections
        
        collapsible_data = [
            ("🎯 PRIMARY DETECTION", "primary", "This section handles the core object detection algorithms."),
            ("📊 DATA ANALYSIS", "secondary", "Visualize and analyze processed data from the detection pipeline."), 
            ("⚙️ VISION SETTINGS", "primary", "Configure camera parameters and vision processing options."),
            ("📈 PERFORMANCE METRICS", "secondary", "Monitor real-time system performance and accuracy.")
        ]
        
        # Use a list to store AnimatedLabel instances within each collapsible section
        self.animated_labels_in_sections = [] 

        for title, color_scheme, description_text in collapsible_data:
            content_vbox = QVBoxLayout()
            content_vbox.setContentsMargins(10, 5, 10, 10) # Padding for content

            # Add the AnimatedLabel
            animated_label = AnimatedLabel(title, color_scheme)
            content_vbox.addWidget(animated_label)
            self.animated_labels_in_sections.append(animated_label) # Keep a reference

            # Add placeholder widgets to demonstrate content
            description_label = QLabel(f"<i>{description_text}</i>")
            description_label.setWordWrap(True)
            content_vbox.addWidget(description_label)
            
            if "SETTINGS" in title:
                slider_label = QLabel("Sensitivity:")
                slider = QSlider(Qt.Horizontal)
                slider.setRange(0, 100)
                slider.setValue(50)
                content_vbox.addWidget(slider_label)
                content_vbox.addWidget(slider)
            elif "METRICS" in title:
                progress_bar = QProgressBar()
                progress_bar.setValue(random.randint(40, 90))
                progress_bar.setFormat("Accuracy: %p%")
                content_vbox.addWidget(progress_bar)
                action_btn = QPushButton("Run Report")
                content_vbox.addWidget(action_btn)


            collapsible_section = CollapsibleSection(title, content_vbox, color_scheme, self)
            labels_container_layout.addWidget(collapsible_section)
            self.collapsible_sections.append(collapsible_section) # Store reference to section

        labels_container_layout.addStretch(1) # Push sections to the top
        content_layout.addLayout(labels_container_layout, 1, 0, 1, 1) # Add the container layout to grid

        # Bottom-Right: Data View Tab Widget
        self.data_view_tab_widget = self._create_data_view_tab_widget()
        content_layout.addWidget(self.data_view_tab_widget, 1, 1, 1, 1)

        main_layout.addLayout(content_layout)

        # --- Footer Buttons (Now Collapsible) ---
        footer_buttons_group = self._create_collapsible_button_group()
        main_layout.addWidget(footer_buttons_group)


    def toggle_all_widgets_disabled(self, checked):
        """
        Disables or enables all major interactive widgets in the main window.
        Updated to correctly handle CollapsibleSection instances.
        """
        self.stats_widget.setDisabled(checked)
        self.standard_controls_group.setDisabled(checked)
        self.data_view_tab_widget.setDisabled(checked)
        
        # Now iterate through the collapsible sections to disable them
        for section in self.collapsible_sections:
            section.setDisabled(checked)


    def _create_standard_controls_group(self):
        """
        Creates and returns a QGroupBox containing various standard control widgets
        wrapped in DraggableControlItem to allow drag-and-drop reordering.
        """
        group_box = QGroupBox("Configuration Controls", self)
        
        # Use a QVBoxLayout directly within the QGroupBox
        self.control_layout = QVBoxLayout(group_box) # Make layout accessible to drop events
        self.control_layout.setSpacing(5) # Spacing between draggable items
        self.control_layout.setAlignment(Qt.AlignTop) # Align items to the top

        # Enable drop events on this group box
        group_box.setAcceptDrops(True)
        # Override drop event handlers for the group box
        group_box.dragEnterEvent = self._group_box_drag_enter_event
        group_box.dragMoveEvent = self._group_box_drag_move_event
        group_box.dropEvent = self._group_box_drop_event

        # List to keep track of draggable items in their current order
        self.draggable_control_items = []

        # Create DraggableControlItem instances for each control and add them to the layout
        radio1 = QRadioButton("Enable Feature A", group_box)
        draggable_radio1 = DraggableControlItem(radio1, "feature_a", group_box)
        self.control_layout.addWidget(draggable_radio1)
        self.draggable_control_items.append(draggable_radio1)

        radio2 = QRadioButton("Enable Feature B", group_box)
        draggable_radio2 = DraggableControlItem(radio2, "feature_b", group_box)
        self.control_layout.addWidget(draggable_radio2)
        self.draggable_control_items.append(draggable_radio2)

        radio3 = QRadioButton("Enable Feature C", group_box)
        draggable_radio3 = DraggableControlItem(radio3, "feature_c", group_box)
        self.control_layout.addWidget(draggable_radio3)
        self.draggable_control_items.append(draggable_radio3)

        checkbox_tristate = QCheckBox("Advanced Mode", group_box)
        checkbox_tristate.setTristate(True)
        checkbox_tristate.setCheckState(Qt.PartiallyChecked)
        draggable_checkbox = DraggableControlItem(checkbox_tristate, "advanced_mode", group_box)
        self.control_layout.addWidget(draggable_checkbox)
        self.draggable_control_items.append(draggable_checkbox)
        
        self.control_layout.addStretch(1) # Pushes widgets to the top

        return group_box

    def _group_box_drag_enter_event(self, event):
        """
        Handles drag enter event for the group box.
        Accepts the proposed action if the MIME data contains text (our item_id).
        """
        if event.mimeData().hasText():
            event.acceptProposedAction()
        else:
            event.ignore()

    def _group_box_drag_move_event(self, event):
        """
        Handles drag move event for the group box.
        Accepts the proposed action if the MIME data contains text.
        """
        if event.mimeData().hasText():
            event.acceptProposedAction()
        else:
            event.ignore()

    def _group_box_drop_event(self, event):
        """
        Handles drop event for the group box, reordering the DraggableControlItem widgets
        within its layout.
        """
        if event.mimeData().hasText():
            source_item_id = event.mimeData().text()
            
            # Find the DraggableControlItem that was dragged based on its ID
            source_item = None
            for item in self.draggable_control_items:
                if item.item_id == source_item_id:
                    source_item = item
                    break

            if not source_item:
                event.ignore()
                return

            pos = event.pos() # Global position of the mouse pointer
            target_index = -1 # Index where the dropped item should be inserted

            # Determine the insertion point based on the mouse position relative to other widgets
            # Iterate through the items currently in the layout to find the target position
            for i in range(self.control_layout.count()):
                widget_at_index = self.control_layout.itemAt(i).widget()
                
                # Ensure it's a DraggableControlItem and not the source item itself
                if widget_at_index and widget_at_index != source_item and isinstance(widget_at_index, DraggableControlItem):
                    # Check if the mouse Y position is above the center of the current widget
                    # This helps in placing the item correctly above or below an existing item
                    if pos.y() < widget_at_index.geometry().center().y():
                        target_index = i
                        break
            
            # If target_index is still -1, it means the item was dropped below all existing items
            # In this case, insert it before the stretch factor (if any) or at the very end
            if target_index == -1:
                # Find the actual count of widgets (excluding stretch)
                widget_count = 0
                for i in range(self.control_layout.count()):
                    if self.control_layout.itemAt(i).widget():
                        widget_count += 1
                target_index = widget_count # Insert at the end of widgets

            # Remove the stretch item if it exists at the end to correctly calculate index
            # This is important to ensure items are inserted into the widget portion of the layout
            stretch_item = None
            if self.control_layout.count() > 0 and self.control_layout.itemAt(self.control_layout.count() - 1).spacerItem():
                stretch_item = self.control_layout.takeAt(self.control_layout.count() - 1)
            
            # Remove the source item from its current position in the layout
            current_index = self.control_layout.indexOf(source_item)
            if current_index != -1:
                self.control_layout.takeAt(current_index)
            
            # Adjust target_index if we removed an item that was before the target position
            if current_index != -1 and current_index < target_index:
                target_index -= 1

            # Insert the source item at the new target index in the layout
            self.control_layout.insertWidget(target_index, source_item)

            # Re-add the stretch item if it was removed
            if stretch_item:
                self.control_layout.addItem(stretch_item)

            # Update the internal list (self.draggable_control_items) to reflect the new order
            # This is crucial for maintaining the logical order of items
            self.draggable_control_items.remove(source_item)
            self.draggable_control_items.insert(target_index, source_item)

            event.acceptProposedAction()
            self._print_current_control_order() # Print the new order to console
        else:
            event.ignore()

    def _print_current_control_order(self):
        """Prints the current order of draggable control items (by their item_id) to the console."""
        order = [item.item_id for item in self.draggable_control_items]
        print(f"Current Control Order: {order}")


    def _create_data_view_tab_widget(self):
        """
        Creates and returns a QTabWidget with two tabs:
        - A System Log tab with a read-only QTextEdit.
        - A Parameters tab with a QTableWidget to display key-value pairs.
        """
        tab_widget = QTabWidget(self)
        tab_widget.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Ignored)

        # --- Tab 1: System Log (QTextEdit) ---
        tab1 = QWidget(tab_widget)
        tab1_layout = QVBoxLayout(tab1)
        log_text_edit = QTextEdit(tab1)
        log_text_edit.setPlainText("System Boot Log...\n"
                                   "Loading modules...\n"
                                   "Network initialized...\n"
                                   "Vision pipeline ready.\n"
                                   "Waiting for input...\n")
        log_text_edit.setReadOnly(True)
        tab1_layout.addWidget(log_text_edit)
        tab_widget.addTab(tab1, "&System Log")

        # --- Tab 2: Parameters Table (QTableWidget) ---
        tab2 = QWidget(tab_widget)
        tab2_layout = QVBoxLayout(tab2)
        param_table = QTableWidget(5, 2, tab2)
        param_table.setHorizontalHeaderLabels(["Parameter", "Value"])
        
        param_table.setItem(0, 0, QTableWidgetItem("Brightness"))
        param_table.setItem(0, 1, QTableWidgetItem("0.8"))
        param_table.setItem(1, 0, QTableWidgetItem("Contrast"))
        param_table.setItem(1, 1, QTableWidgetItem("1.2"))
        param_table.setItem(2, 0, QTableWidgetItem("Gain"))
        param_table.setItem(2, 1, QTableWidgetItem("50"))
        param_table.horizontalHeader().setStretchLastSection(True) 
        
        tab2_layout.addWidget(param_table)
        tab_widget.addTab(tab2, "&Parameters")

        return tab_widget

    def _create_collapsible_button_group(self):
        """
        Creates a collapsible group box for the footer buttons.
        """
        collapsible_group = QGroupBox()
        # Remove internal margins for the group box to make the header look seamless
        collapsible_group.setContentsMargins(0, 0, 0, 0) 

        # Header for the collapsible section (a QToolButton)
        self.collapse_button = QToolButton(collapsible_group)
        self.collapse_button.setObjectName("CollapsibleButton") # For CSS styling
        self.collapse_button.setText("Control Panel ▶") # Default to collapsed
        self.collapse_button.setCheckable(True)
        self.collapse_button.setChecked(False) # Start collapsed (arrow pointing right)
        self.collapse_button.setToolButtonStyle(Qt.ToolButtonTextBesideIcon) # Icon beside text
        self.collapse_button.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Preferred
        )
        
        # We'll rely on CSS for the arrow indicator, but you could set icons here if needed
        # self.collapse_button.setIcon(QIcon('path/to/arrow_right.png')) # For collapsed state

        # Content for the collapsible section (the actual footer buttons)
        self.collapsible_content = QWidget()
        self.collapsible_content.setObjectName("CollapsibleContent") # For potential future styling
        button_layout = QHBoxLayout(self.collapsible_content)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(10, 10, 10, 10) # Add some padding around buttons

        close_btn = QPushButton("🚪 EXIT", self.collapsible_content)
        close_btn.setObjectName("ExitButton")
        close_btn.clicked.connect(self.close)
        
        help_btn = QPushButton("💡 HELP", self.collapsible_content)
        help_btn.setObjectName("HelpButton")
        help_btn.clicked.connect(self.show_enhanced_help)
        
        random_btn = QPushButton("🎲 SURPRISE", self.collapsible_content)
        random_btn.setObjectName("RandomButton")
        random_btn.clicked.connect(self.random_action)
        
        button_layout.addStretch() # Pushes buttons to the right
        button_layout.addWidget(help_btn)
        button_layout.addWidget(random_btn)
        button_layout.addWidget(close_btn)

        # Main layout for the collapsible group
        collapsible_layout = QVBoxLayout(collapsible_group)
        collapsible_layout.setContentsMargins(0, 0, 0, 0) # No margins for the groupbox layout itself
        collapsible_layout.setSpacing(0) # No spacing between header and content
        collapsible_layout.addWidget(self.collapse_button) # Add the toggle button
        collapsible_layout.addWidget(self.collapsible_content) # Add the content widget

        # Connect the collapse button to toggle visibility
        self.collapse_button.toggled.connect(self._toggle_footer_buttons_visibility)

        # Initially hide the content to start in a collapsed state
        self.collapsible_content.hide()

        return collapsible_group

    def _toggle_footer_buttons_visibility(self, checked):
        """
        Toggles the visibility of the footer buttons and updates the collapse button text.
        """
        if checked:
            # Expanded state
            self.collapsible_content.show()
            self.collapse_button.setText("Control Panel ▼") # Down arrow
        else:
            # Collapsed state
            self.collapsible_content.hide()
            self.collapse_button.setText("Control Panel ▶") # Right arrow


    def show_enhanced_help(self):
        """
        Displays an informative help message with details about the application's features.
        """
        help_text = """
        <b><span style='font-size:16px;'>🔍 COMPUTER VISION INTERFACE</span></b>
        <br><br>
        🎯 Click any detection label to trigger analysis
        📊 Monitor real-time performance metrics
        ⚙️ Configure vision settings and parameters
        📈 Track processing statistics and accuracy
        <br><br>
        <b>Features:</b>
        <ul>
            <li>Dynamic visual feedback system</li>
            <li>Real-time performance monitoring</li>
            <li>Professional CV-themed interface</li>
            <li>Interactive component testing</li>
            <li>Clean, high-contrast design</li>
        </ul>
        <br>
        Perfect for computer vision applications! 🚀
        """
        
        msg = QMessageBox(self)
        msg.setWindowTitle("💡 Interface Guide")
        msg.setText(help_text)
        msg.exec_()

    def random_action(self):
        """
        Performs a random action within the UI, such as triggering an animation,
        updating a stat, or showing a random system update message.
        Updated to pulse AnimatedLabels within CollapsibleSections.
        """
        actions = [
            lambda: QMessageBox.information(self, "Random Event", "A cosmic ray just flipped a bit!"),
            lambda: self.style_combo_box.setCurrentIndex(random.randint(0, self.style_combo_box.count() - 1)),
            lambda: self.data_view_tab_widget.setCurrentIndex(random.randint(0, self.data_view_tab_widget.count() - 1)),
            lambda: self.toggle_all_widgets_disabled(not self.disable_widgets_checkbox.isChecked()),
            lambda: self._pulse_random_animated_label() # Call a helper method for clarity and correctness
        ]
        
        random.choice(actions)()

        system_messages = [
            "🎯 Detection algorithm optimized!",
            "📊 Analysis complete - 98% accuracy!",
            "⚙️ Vision parameters updated!",
            "📈 Performance metrics logged!",
            "🔍 Computer vision model trained!",
            "💻 Processing pipeline ready!",
            "🚀 Real-time detection enabled!",
            "✅ System calibration successful!"
        ]
        
        msg = QMessageBox(self)
        msg.setWindowTitle("💻 System Update")
        msg.setText(random.choice(system_messages))
        msg.exec_()

    def _pulse_random_animated_label(self):
        """
        Helper method to find and pulse a random AnimatedLabel within any
        of the collapsible sections.
        """
        if self.collapsible_sections:
            random_section = random.choice(self.collapsible_sections)
            # Iterate through the content layout of the chosen section to find an AnimatedLabel
            target_label = None
            for i in range(random_section.content_area.layout().count()):
                widget = random_section.content_area.layout().itemAt(i).widget()
                if isinstance(widget, AnimatedLabel):
                    target_label = widget
                    break
            if target_label:
                target_label.pulse_animation()


if __name__ == '__main__':
    import sys
    from PIL import Image, ImageDraw
    import os

    # Function to create simple arrow images
    def create_arrow_image(filename, direction):
        img_size = 24
        img = Image.new('RGBA', (img_size, img_size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        line_color = (236, 240, 241, 255) # Light grey, matching text color

        if direction == "up":
            draw.polygon([(img_size/2, 5), (5, img_size-5), (img_size-5, img_size-5)], fill=line_color)
        elif direction == "down":
            draw.polygon([(img_size/2, img_size-5), (5, 5), (img_size-5, 5)], fill=line_color)
        elif direction == "right": # For collapsed state
            draw.polygon([(img_size-5, img_size/2), (5, 5), (5, img_size-5)], fill=line_color)

        img.save(filename)

    # Create dummy arrow images if they don't exist
    if not os.path.exists("arrow_up.png"):
        create_arrow_image("arrow_up.png", "up")
    if not os.path.exists("arrow_down.png"):
        create_arrow_image("arrow_down.png", "down")
    if not os.path.exists("arrow_right.png"): # For collapsed state (pointing right)
        create_arrow_image("arrow_right.png", "right")

    # Dummy checkbox images
    if not os.path.exists("unchecked_checkbox.png"):
        img = Image.new('RGBA', (18, 18), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        draw.rectangle([1, 1, 16, 16], outline=(52, 152, 219), width=2)
        img.save("unchecked_checkbox.png")
    if not os.path.exists("checked_checkbox.png"):
        img = Image.new('RGBA', (18, 18), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        draw.rectangle([1, 1, 16, 16], fill=(52, 152, 219))
        img.save("checked_checkbox.png")

    app = QApplication(sys.argv)
    app.setStyleSheet(GLOBAL_STYLESHEET) # Apply the global stylesheet
    main_window = EnhancedMainWindow()
    main_window.show()
    sys.exit(app.exec_())