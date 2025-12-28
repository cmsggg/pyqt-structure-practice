from dataclasses import dataclass


# NOTE
# 작은 위젯에 사용 ( 상태 변경이 많지 않을 때 )
# 이벤트 처리 후 상태를 변경하고, refresh_ui 같은 함수를 호출해서 UI 갱신
# 사실상 View와 Controller가 합쳐진 구조라고 이해하면 됨

@dataclass
class CameraState:
    is_running: bool = False
    fps: int = 10
    status_text: str = "STOPPED"

class CameraView(QWidget):
    def __init__(self):
        self.state = CameraState()
        self.refresh_ui()

    def on_start_clicked(self):
        self.state.is_running = True
        self.state.status_text = "RUNNING"
        self.refresh_ui()

    def refresh_ui(self):
        self.statusLabel.setText(self.state.status_text)
        self.startBtn.setText("Stop" if self.state.is_running else "Start")