"""MP4 video writer converting Pygame surfaces directly via OpenCV."""
from pathlib import Path
import cv2
import numpy as np
import pygame


class Mp4Recorder:
    """Streams Pygame surfaces into an MP4 video file at fixed FPS."""

    def __init__(self, output_path: Path, size: tuple[int, int], fps: int = 30) -> None:
        self.output_path = Path(output_path)
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        self.size = size
        self.fps = fps
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        self._writer = cv2.VideoWriter(str(self.output_path), fourcc, float(fps), size)
        if not self._writer.isOpened():
            raise RuntimeError(f"No se pudo abrir VideoWriter para {self.output_path}")
        self.frame_count = 0

    def write_surface(self, surface: pygame.Surface) -> None:
        """Capture one Pygame surface frame and append it to the MP4."""
        raw = pygame.image.tobytes(surface, "RGB")
        arr = np.frombuffer(raw, dtype=np.uint8).reshape((self.size[1], self.size[0], 3))
        bgr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
        self._writer.write(bgr)
        self.frame_count += 1

    def close(self) -> None:
        """Finalize and flush the MP4 file."""
        if self._writer is not None:
            self._writer.release()
            self._writer = None
