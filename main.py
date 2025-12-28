# NOTE: Widget의 폴더 구조와 import 방식에 대한 연습용 프로젝트
# NOTE: Common에 대한 __init__.py 설정도 연습


import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from widget import Rainbow

class Main(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 Test")
        self.setMinimumSize(1280, 720)

        camera = Rainbow()
        self.setCentralWidget(camera.view)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mainWindow = Main()   # 메인윈도우 선언
    mainWindow.show()   # 메인윈도우를 출력
    sys.exit(app.exec_())