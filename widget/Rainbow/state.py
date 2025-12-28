from dataclasses import dataclass

@dataclass
class CameraState:
    is_running: bool = False
    fps: int = 10
    status_text: str = "STOPPED"
    last_error: str | None = None
    frame_count: int = 0