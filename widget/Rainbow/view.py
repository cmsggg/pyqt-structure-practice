from typing import TYPE_CHECKING
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout

from .signal import CameraSignal
from .controller import CameraController
from .state import CameraState

class CameraView(QWidget):

    def __init__(self, signal: CameraSignal, controller: CameraController):
        super().__init__()

        self.signal = signal
        self._controller = controller

        self.setWindowTitle("Pattern B + Worker Example")

        self.lbl_status = QLabel("status")
        self.lbl_status.setAlignment(Qt.AlignCenter)

        self.lbl_count = QLabel("frame_count")
        self.lbl_count.setAlignment(Qt.AlignCenter)

        self.lbl_image = QLabel("No Frame")
        self.lbl_image.setAlignment(Qt.AlignCenter)
        self.lbl_image.setMinimumHeight(220)

        self.btn_toggle = QPushButton("Start")
        self.btn_toggle.clicked.connect(self._controller.toggle)

        layout = QVBoxLayout(self)
        layout.addWidget(self.lbl_status)
        layout.addWidget(self.lbl_count)
        layout.addWidget(self.lbl_image)
        layout.addWidget(self.btn_toggle)

        # signal 연결
        self.signal.state_changed.connect(self.render_state)
        self.signal.frame_ready.connect(self.render_frame)
        self.signal.error.connect(self.render_error)

        # 초기 렌더
        self.render_state(self._controller.state)

    def render_state(self, state: CameraState):
        self.lbl_status.setText(f"{state.status_text} (fps={state.fps})")
        self.lbl_count.setText(f"frames: {state.frame_count}")
        self.btn_toggle.setText("Stop" if state.is_running else "Start")

        if state.last_error:
            self.lbl_status.setText(f"{state.status_text}: {state.last_error}")

    def render_frame(self, img: QImage):
        self.lbl_image.setPixmap(QPixmap.fromImage(img))

    def render_error(self, msg: str):
        # 간단히 상태 라벨에 표시(실무에선 QMessageBox, 로그 패널 등)
        self.lbl_status.setText(f"ERROR: {msg}")
