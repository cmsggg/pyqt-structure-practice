from typing import TYPE_CHECKING
from PyQt5.QtCore import QObject
from PyQt5.QtGui import QImage

from .worker import CameraWorker
from .service import CameraService

if TYPE_CHECKING:
    from .signal import CameraSignal
    from .state import CameraState


# NOTE: 로직의 결과가 ui를 조작하는 것이라면 여기가 아닌 view.py에 명세함
# NOTE: 혹은 특정 작업 후 UI 조작만 view.py로 올려서 처리하는게 맞음

# NOTE: 이 분할 구조의 핵심은 책임을 어떤 파일이 담당하냐의 기준

class CameraController(QObject):
    def __init__(self, state: "CameraState", signal: "CameraSignal"):
        super().__init__()
        self._state = state
        self.signal = signal
        self._service = CameraService()
        self._worker: "CameraWorker" | None = None

    @property
    def state(self) -> "CameraState":
        return self._state

    def toggle(self):
        if self._state.is_running:
            self.stop()
        else:
            self.start()

    def start(self):
        if self._state.is_running:
            return

        # 상태 갱신 (UI 스레드)
        self._state.is_running = True
        self._state.status_text = "STARTING..."
        self._state.last_error = None
        self.signal.state_changed.emit(self._state)

        # worker 생성/시작
        self._worker = CameraWorker(self._service, fps=self._state.fps)
        self._worker.frame.connect(self._on_frame_from_worker)       # worker -> controller
        self._worker.failed.connect(self._on_error_from_worker)
        self._worker.started_running.connect(self._on_worker_started)
        self._worker.stopped_running.connect(self._on_worker_stopped)
        self._worker.start()

    def stop(self):
        if not self._state.is_running:
            return

        self._state.status_text = "STOPPING..."
        self.signal.state_changed.emit(self._state)

        if self._worker:
            self._worker.stop()
            self._worker.wait()
            self._worker = None
        # stopped 신호에서 최종 상태 정리

    # ---- worker 결과 처리 (여기가 핵심: worker는 state를 안 건드리고, controller가 state를 갱신)
    def _on_worker_started(self):
        self._state.status_text = "RUNNING"
        self.signal.state_changed.emit(self._state)

    def _on_worker_stopped(self):
        self._state.is_running = False
        self._state.status_text = "STOPPED"
        self.signal.state_changed.emit(self._state)

    def _on_frame_from_worker(self, img: QImage):
        # 상태 갱신(프레임 카운트 등)
        self._state.frame_count += 1

        # 프레임은 별도 신호로 view에 바로 전달(매 프레임마다 state 전체를 갈아끼우지 않기 위해)
        self.signal.frame_ready.emit(img)

        # 라벨/버튼 텍스트 같은 UI가 frame_count를 보여줘야 하면 state_changed도 emit
        # 너무 자주 울리면 부담이니, 예시로 10프레임마다만 갱신
        if self._state.frame_count % 10 == 0:
            self.signal.state_changed.emit(self._state)

    def _on_error_from_worker(self, msg: str):
        self._state.last_error = msg
        self._state.status_text = "ERROR"
        self.signal.error.emit(msg)
        self.signal.state_changed.emit(self._state)
        self.stop()
