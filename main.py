import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QFont
from PyQt5.Qt import QStyleFactory

from main_window import EnhancedMainWindow
from styles import GLOBAL_STYLESHEET

def main():
    """
    Main function to initialize and run the PyQt5 application.
    """
    app = QApplication(sys.argv)

    # Set a default font for the entire application for consistency
    app.setFont(QFont('Segoe UI', 9))

    # Apply a default style (e.g., 'Fusion' for a modern look)
    app.setStyle(QStyleFactory.create('Fusion'))

    # Apply the global stylesheet defined in styles.py
    app.setStyleSheet(GLOBAL_STYLESHEET)

    # Create and show the main application window
    main_window = EnhancedMainWindow()
    main_window.show()

    # Start the PyQt event loop
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
