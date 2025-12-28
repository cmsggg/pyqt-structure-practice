
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QSizePolicy

class Testb(QWidget):

    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet("background-color: green;")
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
