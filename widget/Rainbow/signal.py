from PyQt5.QtCore import QObject, pyqtSignal
from PyQt5.QtGui import QImage

class CameraSignal(QObject):
    state_changed = pyqtSignal(object)   # "상태 전체"를 넘겨주는 방식 (추천)
    frame_ready = pyqtSignal(QImage)          # 프레임은 별도 신호로 (UI 최적화에 유리)
    error = pyqtSignal(str)