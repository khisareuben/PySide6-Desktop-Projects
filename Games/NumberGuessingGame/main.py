import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from main_window import MainWindow
from PySide6.QtGui import QIcon

def main():
    BASE_DIR = Path(__file__).resolve().parent
    ICON_DIR = BASE_DIR / "assets" / "icons" / "icon.jpg"
    print("Icon exists?", ICON_DIR.exists())
    print("Icon path:", ICON_DIR)
    app = QApplication(sys.argv)
    app.setApplicationName("Number Guessing Game")
    app.setStyle("Fusion")
    app.setWindowIcon(QIcon(str(ICON_DIR)))

    try:
        path = BASE_DIR / "style.qss"
        with open(path, "r") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        pass

    icon = QIcon(str(ICON_DIR))
    window = MainWindow()
    window.setWindowIcon(icon)
    window.showMaximized()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()