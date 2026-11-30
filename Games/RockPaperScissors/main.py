import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Rock Paper Scissors")
    app.setStyle("Fusion")

    try:
        BASE_DIR = Path(__file__).resolve().parent
        path = BASE_DIR / "style.qss"
        with open(path, "r") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        pass

    window = MainWindow()
    window.showMaximized()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()