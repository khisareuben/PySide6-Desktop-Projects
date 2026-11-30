from PySide6.QtWidgets import QMainWindow
from widget import MainWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rock Paper Scissors")
        self.resize(1000, 700)
        self.ui = MainWidget()
        self.setCentralWidget(self.ui)