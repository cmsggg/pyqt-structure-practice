
from PyQt5.QtCore import Qt

def clickParentEvent(type):
    if type == Qt.LeftButton:
        print("좌클릭")
    elif type == Qt.RightButton:
        print("우클릭")
    