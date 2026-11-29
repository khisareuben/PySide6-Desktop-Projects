from PySide6.QtWidgets import QMainWindow
from widget import MainWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Number Guessing Game")
        self.resize(1000, 700)
        self.setMinimumWidth(1000)
        self.setMinimumHeight(700)
        self.setCentralWidget(MainWidget())