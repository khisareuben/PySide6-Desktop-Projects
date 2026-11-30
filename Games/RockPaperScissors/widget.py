from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QPushButton
from PySide6.QtCore import Qt, QSize
import qtawesome as qta
from PySide6.QtGui import QPixmap
import random

class MainWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setObjectName("mainWidget")

        self.user_score = 0
        self.robot_score = 0

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30,30,30,30)
        layout.setSpacing(40)

        self.title = QLabel("ROCK PAPER SCISSORS")
        self.title.setObjectName("title")
        layout.addWidget(self.title, alignment=Qt.AlignmentFlag.AlignCenter)

        # players card
        self.players_card = QFrame()
        self.players_card.setObjectName("players_card")
        self.players_card.setContentsMargins(10,0,10,0)
        self.players_card.setMinimumWidth(720)
        self.players_card.setMinimumHeight(90)
        self.players_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.players_card.setFrameShadow(QFrame.Shadow.Raised)
        layout.addWidget(self.players_card, alignment=Qt.AlignmentFlag.AlignCenter)

        players_card_layout = QHBoxLayout(self.players_card)
        self.user_icon = QLabel()
        self.user_icon.setFixedSize(37,32)
        self.user_icon.setPixmap(qta.icon('fa6s.user', color="white").pixmap(40,40))
        self.user_icon.setObjectName("user_icon")
        self.user_label = QLabel("YOU: 0")
        self.user_label.setObjectName("user_label")
        players_card_layout.addWidget(self.user_icon)
        players_card_layout.addWidget(self.user_label)
        players_card_layout.addStretch()


        self.vs = QLabel("VS")
        self.vs.setObjectName("vs")
        players_card_layout.addWidget(self.vs)
        players_card_layout.addStretch()

        self.robot_icon = QLabel()
        self.robot_icon.setFixedSize(37,32)
        self.robot_icon.setPixmap(qta.icon('mdi.robot', color="white").pixmap(40,40))
        self.robot_icon.setObjectName("robot_icon")
        self.robot_label = QLabel("Computer: 0")
        self.robot_label.setObjectName("computer_label")
        players_card_layout.addWidget(self.robot_icon)
        players_card_layout.addWidget(self.robot_label)

        # Display choices card
        self.choice_card = QFrame()
        self.choice_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.choice_card.setFrameShadow(QFrame.Shadow.Raised)
        self.choice_card.setContentsMargins(10,10,10,10)
        self.choice_card.setMinimumHeight(300)
        self.choice_card.setObjectName("choice_card")
        layout.addWidget(self.choice_card)

        choice_card_layout = QHBoxLayout(self.choice_card)

        #first column card in the choice card
        self.firstColumn = QFrame()
        self.firstColumn.setFrameShape(QFrame.Shape.StyledPanel)
        self.firstColumn.setContentsMargins(0,0,0,0)
        self.firstColumn.setObjectName("firstColumn")
        choice_card_layout.addWidget(self.firstColumn)

        firstColumn_layout = QVBoxLayout(self.firstColumn)

        self.player_choice = QLabel("PLAYER'S CHOICE")
        self.player_choice.setObjectName("player_choice")
        self.player_choice_icon = QLabel()
        self.player_choice_icon.setPixmap(qta.icon('fa5s.question', color="white").pixmap(90,90))
        self.player_choice_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.player_choice_icon.setObjectName("player_choice_icon")
        firstColumn_layout.addWidget(self.player_choice, alignment=Qt.AlignmentFlag.AlignHCenter)
        firstColumn_layout.addWidget(self.player_choice_icon, alignment=Qt.AlignmentFlag.AlignHCenter)

        #second column card in the choice card
        self.secondColumn = QFrame()
        self.secondColumn.setFrameShape(QFrame.Shape.StyledPanel)
        self.secondColumn.setContentsMargins(0,0,0,0)
        self.secondColumn.setObjectName("secondColumn")
        choice_card_layout.addWidget(self.secondColumn)

        secondColumn_layout = QVBoxLayout(self.secondColumn)

        self.middle = QLabel("VS")
        self.middle.setObjectName("middle")
        self.middle_label = QLabel("Make your move!")
        self.middle_label.setObjectName("middle_label")
        secondColumn_layout.addWidget(self.middle, alignment=Qt.AlignmentFlag.AlignCenter)
        secondColumn_layout.addWidget(self.middle_label, alignment=Qt.AlignmentFlag.AlignCenter)


        #third column card in the choice card
        self.thirdColumn = QFrame()
        self.thirdColumn.setFrameShape(QFrame.Shape.StyledPanel)
        self.thirdColumn.setContentsMargins(0,0,0,0)
        self.thirdColumn.setObjectName("thirdColumn")
        choice_card_layout.addWidget(self.thirdColumn)

        thirdColumn_layout = QVBoxLayout(self.thirdColumn)

        self.computer_choice = QLabel("COMPUTER'S CHOICE")
        self.computer_choice.setObjectName("computer_choice")
        self.computer_choice_icon = QLabel()
        self.computer_choice_icon.setPixmap(qta.icon('fa5s.question', color="white").pixmap(90,90))
        self.computer_choice_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.computer_choice_icon.setObjectName("computer_choice_icon")
        thirdColumn_layout.addWidget(self.computer_choice, alignment=Qt.AlignmentFlag.AlignCenter)
        thirdColumn_layout.addWidget(self.computer_choice_icon, alignment=Qt.AlignmentFlag.AlignCenter)


        #buttons card
        self.buttons_card = QFrame()
        self.buttons_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.buttons_card.setFrameShadow(QFrame.Shadow.Raised)
        self.buttons_card.setContentsMargins(0,0,0,0)
        layout.addWidget(self.buttons_card, alignment=Qt.AlignmentFlag.AlignCenter)

        buttons_card_layout = QHBoxLayout(self.buttons_card)
        buttons_card_layout.setSpacing(30)

        self.rock_btn = QPushButton("Rock")
        self.rock_btn.setIcon(qta.icon('fa6s.hand-fist', color="white").pixmap(100,100))
        self.rock_btn.setObjectName("rock_btn")
        self.rock_btn.setFixedSize(230,90)
        self.rock_btn.setIconSize(QSize(50,50))
        buttons_card_layout.addWidget(self.rock_btn)

        self.paper_btn = QPushButton("Paper")
        self.paper_btn.setIcon(qta.icon('fa5s.hand-paper', color="white"))
        self.paper_btn.setObjectName("paper_btn")
        self.paper_btn.setFixedSize(230,90)
        self.paper_btn.setIconSize(QSize(50,50))
        buttons_card_layout.addWidget(self.paper_btn)

        self.scissors_btn = QPushButton("Scissors")
        self.scissors_btn.setIcon(qta.icon('fa6s.hand-scissors', color="white"))
        self.scissors_btn.setObjectName("scissors_btn")
        self.scissors_btn.setFixedSize(230,90)
        self.scissors_btn.setIconSize(QSize(50,50))
        buttons_card_layout.addWidget(self.scissors_btn)

        self.reset_btn = QPushButton("Reset")
        self.reset_btn.setIcon(qta.icon('fa6s.arrow-rotate-right', color="white"))
        self.reset_btn.setObjectName("reset_btn")
        self.reset_btn.setFixedSize(230,90)
        self.reset_btn.setIconSize(QSize(50,50))
        buttons_card_layout.addWidget(self.reset_btn)

        layout.addStretch()

        self.icons = {
            "rock": "fa6s.hand-fist",
            "paper": "fa5s.hand-paper",
            "scissors": "fa6s.hand-scissors"
        }

        # If you have 3 buttons like this:
        self.rock_btn.clicked.connect(lambda: self.play("rock"))
        self.paper_btn.clicked.connect(lambda: self.play("paper"))
        self.scissors_btn.clicked.connect(lambda: self.play("scissors"))
        self.reset_btn.clicked.connect(self.reset_game)


    def play(self, player_choice):
        # 1. Computer picks randomly
        choices = ["rock", "paper", "scissors"]
        robot_choice = random.choice(choices)

        # 2. Update the choice card icons
        self.player_choice_icon.setPixmap(
            qta.icon(self.icons[player_choice], color="white").pixmap(60, 60)
        )
        self.computer_choice_icon.setPixmap(
            qta.icon(self.icons[robot_choice], color="white").pixmap(60, 60)
        )

        # 3. Update the text under icons
        self.player_choice.setText(player_choice.upper())
        self.computer_choice.setText(robot_choice.upper())

        # 4. Decide winner
        if player_choice == robot_choice:
            result = "DRAW!"
            result_color = "gray"
        elif (player_choice == "rock" and robot_choice == "scissors") or \
            (player_choice == "paper" and robot_choice == "rock") or \
            (player_choice == "scissors" and robot_choice == "paper"):
            result = "YOU WIN!"
            result_color = "#22c55e"  # green
            self.user_score += 1
        else:
            result = "ROBOT WINS!"
            result_color = "#ef4444"  # red
            self.robot_score += 1

        # 5. Update score labels in players_card
        self.user_label.setText(f"YOU:  {self.user_score}")
        self.robot_label.setText(f"ROBOT:  {self.robot_score}")

        # 6. Show result - you need a label for this in your choice_card
        # If you don't have one yet, add: self.result_label = QLabel()
        self.middle_label.setText(result)
        self.middle_label.setStyleSheet(f"color: {result_color}; font-size: 22px; font-weight: bold;")

    def reset_game(self):
        self.user_score = 0
        self.robot_score = 0
        self.user_label.setText("YOU:  0")
        self.robot_label.setText("ROBOT:  0")
        self.middle_label.setText("MAKE YOUR MOVE")
        self.player_choice_icon.setPixmap(qta.icon('fa5s.question', color="white").pixmap(90, 90))
        self.computer_choice_icon.setPixmap(qta.icon('fa5s.question', color="white").pixmap(90, 90))
        self.player_choice.setText("PLAYER'S CHOICE")
        self.computer_choice.setText("ROBOT'S CHOICE")




