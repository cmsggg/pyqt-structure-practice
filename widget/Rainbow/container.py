from .view import CameraView
from .signal import CameraSignal
from .state import CameraState
from .controller import CameraController


class Container:

    # DI용 코드
    def __init__(self):
        self.state = CameraState()
        self.signal = CameraSignal()
        self.controller = CameraController(self.state, self.signal)
        self.view = CameraView(self.signal, self.controller)