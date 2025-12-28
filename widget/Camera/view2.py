from dataclasses import dataclass
from PyQt5.QtCore import QObject, pyqtSignal

# NOTE
# 여러 Widget이 같은 상태를 참조하거나, worker에서 상태를 변화시키고 이가 ui로 올라와야할 때 사용
# 상태가 변경되면 Signal을 emit, View는 그 Signal을 받아서 갱신

# 상태 변경은 Controller 에서만
# Worker에서는 state를 직접 수정하지 말고, Signal에 대한 emit만 진행

# State는 한 View에 대하여 여러 개 일 수 있음
# Controller는 웬만하면 한 View에 대해 1개만 유지 ( Logic이 모여있는 파일 )
# Controller 내부에서 호출되는 비즈니스 로직은 Service로 분리 ( 여러 개 일 수 있음)
# 필요하다면 State의 __repr__ 를 이용하여 디버깅할 수 있음 ( 편리함 )

@dataclass
class CameraState:
    is_running: bool = False
    fps: int = 10
    last_error: str | None = None

class CameraSignal(QObject):
    state_changed = pyqtSignal()  # "상태가 바뀜"을 알리는 신호

class CameraController:
    def __init__(self):
        self.state = CameraState()
        self.signal = CameraSignal()

    def set_running(self, running: bool):
        self.state.is_running = running
        self.signal.state_changed.emit()

class CameraView(QWidget):
    def __init__(self, controller):
        self.controller = controller
        self.controller.signal.state_changed.connect(self.refresh_ui)
        self.refresh_ui()

    def refresh_ui(self):
        self.btn.setText("Stop" if self.controller.state.is_running else "Start")