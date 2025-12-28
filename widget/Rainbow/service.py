import random
from PyQt5.QtGui import QImage

class CameraService:

    def get_frame(self) -> QImage:
        img = QImage(320, 180, QImage.Format_RGB32)
        img.fill(random.randint(0, 0xFFFFFF))
        return img