GLOBAL_STYLESHEET = """
    /* Base styles for all QWidget elements */
    QWidget {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #34495e, stop:0.5 #2c3e50, stop:1 #455a6b); /* Gradient background */
        color: white; /* Default text color */
        font-family: 'Segoe UI', sans-serif; /* Modern, clean font */
    }

    /* Default label color */
    QLabel {
        color: white;
    }

    /* Styles specifically for AnimatedLabel (your custom labels) */
    AnimatedLabel {
        font-size: 16px;
        color: white;
        padding: 15px 25px;
        border-radius: 15px;
        border: 2px solid transparent; /* Transparent border, changes on hover */
        font-weight: bold;
        margin: 5px; /* Margin around each label */
    }
    AnimatedLabel[color_scheme="primary"] {
        /* Primary color scheme for labels */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #5B0E2D, stop:1 #470f27); /* Dark red/purple gradient */
    }
    AnimatedLabel[color_scheme="primary"]:hover {
        /* Hover effect for primary labels */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #470f27, stop:1 #300a11);
        border: 2px solid #ffffff; /* White border on hover */
    }
    AnimatedLabel[color_scheme="secondary"] {
        /* Secondary color scheme for labels */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #34495e, stop:1 #455a6b); /* Dark blue/grey gradient */
    }
    AnimatedLabel[color_scheme="secondary"]:hover {
        /* Hover effect for secondary labels */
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
        min-width: 100px; /* Ensure consistent button width */
    }
    QPushButton#ExitButton { /* Specific ID for Exit button */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #e74c3c, stop:1 #c0392b); /* Red gradient */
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
            stop:0 #3498db, stop:1 #2980b9); /* Blue gradient */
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
            stop:0 #34495e, stop:1 #2c3e50); /* Dark blue/grey gradient */
    }
    QPushButton#RandomButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #455a6b, stop:1 #34495e);
    }

    /* Styles for QMessageBox */
    QMessageBox {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
            stop:0 #2c3e50, stop:1 #34495e); /* Dark gradient for message box */
        color: white;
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

    /* Styles for QFrame (used by StatsWidget and others) */
    QFrame {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #34495e, stop:1 #2c3e50); /* Dark grey gradient */
        border: 2px solid #3498db; /* Blue border */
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
            stop:0 #2ecc71, stop:0.5 #f39c12, stop:1 #e74c3c); /* Rainbow gradient */
        border-radius: 3px;
    }

    /* Styles for QGroupBox and its internal widgets */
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
    /* Ensure all common children of QGroupBox have white text */
    QGroupBox QLabel, QGroupBox QRadioButton, QGroupBox QCheckBox,
    QGroupBox QLineEdit, QGroupBox QSpinBox, QGroupBox QDateTimeEdit,
    QGroupBox QSlider, QGroupBox QScrollBar, QGroupBox QDial,
    QGroupBox QTableWidget, QGroupBox QTextEdit, QGroupBox QComboBox {
        color: white;
    }
    /* Input fields within group boxes */
    QGroupBox QLineEdit, QGroupBox QSpinBox, QGroupBox QGroupBox QDateTimeEdit,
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
        border-bottom-color: #34495e; /* Same as pane background to hide border */
        border-top-left-radius: 4px;
        border-top-right-radius: 4px;
        min-width: 8ex;
        padding: 8px;
        color: white;
    }
    QTabBar::tab:selected {
        background: #2c3e50; /* Selected tab background */
        border-bottom-color: #2c3e50; /* Match pane color to make it seem connected */
        font-weight: bold;
    }
    QTabBar::tab:hover {
        background: #455a6b;
    }
"""
