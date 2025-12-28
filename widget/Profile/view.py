
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import QWidget, QSizePolicy
from .controller import clickParentEvent
from .state import ProfileState

class Profile(QWidget):
    clickParentSiganl = pyqtSignal(Qt.MouseButton)

    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet("background-color: red;")
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.initSignal()

        self.profile = ProfileState("minseok", "inchoen", "cono", 30)
        print(self.profile)

    def initSignal(self):
        self.clickParentSiganl.connect(clickParentEvent)

    # NOTE: 이렇게 처리해도 MVC 모델 구조를 따라가는 것은 맞지만, PyQt 스럽지는 않음 ( 추구하는 바에 맞지 않음 )
    # NOTE: 이벤트 객체를 직접 넘기는 것이 PyQt 스럽지 않음 -> View는 Singal만 쏘고, Controller는 Signal을 받아서 처리하는 구조가 좋음
    def mousePressEvent(self, event):
        # clickParentEvent(event)
        # NOTE: 이런식으로 직접 호출하는 것은 결합도가 높아짐 ( Signal로 해결 )
        # NOTE: View는 무슨 일이 일어났다만 알림 / Controller는 무슨일을 할지를 결정

        self.clickParentSiganl.emit(event.button())
        # NOTE: 이런식으로 Signal을 단순히 "쏘기만" 하는게 좋은 구조

        print("mousepressevent", self.profile)

    
