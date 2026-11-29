from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QFrame, QStatusBar
from PySide6.QtCore import Qt
import qtawesome as qta
from PySide6.QtGui import QPixmap
import random

class MainWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setObjectName("MainWidget")
        self.attempts_left = 7

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 60, 0, 20)
        layout.setSpacing(20)

        self.title = QLabel("Number Guessing Game")
        self.title.setObjectName("title")
        self.subtitle = QLabel("Guess the number between 1 and 100")
        self.subtitle.setObjectName("subtitle")
        layout.addWidget(self.title, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(self.subtitle, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.card = QFrame()
        self.card.setObjectName("card")
        self.card.setContentsMargins(10,20,10,20)
        self.card.setFrameShape(QFrame.Shape.StyledPanel)
        self.card.setFrameShadow(QFrame.Shadow.Raised)
        layout.addWidget(self.card, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.card_layout = QVBoxLayout(self.card)
        self.icon_label = QLabel("")
        self.icon_label.setFixedSize(37,32)
        self.icon_label.setPixmap(qta.icon('mdi.target', color="blue").pixmap(40,40))
        self.icon_label.setObjectName("icon_label")
        self.scope_title = QLabel("You have 7 attempts remaining.")
        self.scope_title.setObjectName("scope_title")

        row1 = QHBoxLayout()
        row1.addWidget(self.icon_label)
        row1.addWidget(self.scope_title)
        self.card_layout.addLayout(row1)

        self.edit_title = QLabel("Your Guess")
        self.edit_title.setObjectName("edit_title")
        self.card_layout.addWidget(self.edit_title)

        input_layout = QHBoxLayout()
        self.line_input = QLineEdit()
        self.line_input.setObjectName("input")
        self.line_input.setPlaceholderText("Enter your guess (1-100)...")
        self.guess_btn = QPushButton("Guess")
        self.guess_btn.setObjectName("input_btn")
        self.guess_btn.setFixedSize(70,40)
        
        input_layout.addWidget(self.line_input)
        input_layout.addWidget(self.guess_btn)
        self.card_layout.addLayout(input_layout)

        self.input_readonly = QLabel("Your result will appear here")
        self.input_readonly.setObjectName("input_readonly")
        layout.addWidget(self.input_readonly, alignment=Qt.AlignmentFlag.AlignHCenter)

        main_row = QHBoxLayout()
        main_row.setSpacing(40)
        self.new_btn = QPushButton("New Game")
        self.new_btn.setObjectName("new_btn")
        self.attempts = QLineEdit("Attempts 7/7")
        self.attempts.setObjectName("attempts")
        self.attempts.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.attempts.setReadOnly(True)
        self.attempts.setFixedWidth(150)
        main_row.addStretch()
        main_row.addWidget(self.new_btn)
        main_row.addWidget(self.attempts)
        main_row.addStretch()
        layout.addLayout(main_row)
        layout.addStretch()

        self.line_input.returnPressed.connect(self.check_guess)
        self.guess_btn.clicked.connect(self.check_guess)
        self.new_btn.clicked.connect(self.start_new_game)

        self.start_new_game()


    def start_new_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts_left = 7
        self.line_input.setEnabled(True)
        self.guess_btn.setEnabled(True)
        self.line_input.clear()
        self.input_readonly.setText("Make your first guess!")
        self.line_input.setFocus()

    def check_guess(self):
        # 3. Get and validate input
        text = self.line_input.text().strip()

        if not text.isdigit():
            self.input_readonly.setText("Please enter a number!")
            return

        guess = int(text)

        if guess < 1 or guess > 100:
            self.input_readonly.setText("Number must be between 1 and 100!")
            return

        # 4. Use up an attempt
        self.attempts_left -= 1
        self.attempts.setText(f"{self.attempts_left}/7")
        self.scope_title.setText(f"You have {self.attempts_left} attempts remaining")
        self.line_input.clear()

        # 5. Check win / lose / hint
        if guess == self.secret_number:
            self.input_readonly.setText(f"🎉 Correct! It was {self.secret_number}")
            self.game_over(win=True)

        elif self.attempts_left == 0:
            self.input_readonly.setText(f"💔 Game Over! Number was {self.secret_number}")
            self.game_over(win=False)

        elif guess < self.secret_number:
            self.input_readonly.setText(f" {text} is Too low! Try higher ↑")

        else: # guess > secret
            self.input_readonly.setText(f"{text} is Too high! Try lower ↓")

    def game_over(self, win):
        self.line_input.setEnabled(False)
        self.guess_btn.setEnabled(False)
        if win:
            self.input_readonly.setStyleSheet("color: #276749; font-weight: bold;")
        else:
            self.input_readonly.setStyleSheet("color: #9B2C2C; font-weight: bold;")
