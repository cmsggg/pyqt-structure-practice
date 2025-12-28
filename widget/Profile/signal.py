from PyQt5.QtCore import Qt, QObject, pyqtSignal

class ProfileSignal(QObject):
    clickParentSiganl = pyqtSignal(Qt.MouseButton)

