from typing import TYPE_CHECKING
import time
from PyQt5.QtCore import pyqtSignal, QThread
from PyQt5.QtGui import QImage

if TYPE_CHECKING:
    from .service import CameraService

class CameraWorker(QThread):
    frame = pyqtSignal(QImage)
    failed = pyqtSignal(str)
    started_running = pyqtSignal()
    stopped_running = pyqtSignal()
    # NOTE: Worker에서는 직접 state를 수정하지 않음 ( Signal로 Controller로 올려주기만 함 )

    def __init__(self, service: "CameraService", fps: int):
        super().__init__()
        self._service = service
        self._fps = fps
        self._running = False

    def run(self):
        self._running = True
        self.started_running.emit()

        try:
            interval = 1.0 / max(1, self._fps)
            while self._running:
                img = self._service.get_frame()
                self.frame.emit(img)
                time.sleep(interval)
        except Exception as e:
            self.failed.emit(str(e))
        finally:
            self.stopped_running.emit()

    def stop(self):
        self._running = False
