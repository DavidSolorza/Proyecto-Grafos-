"""Headless Pygame driver that simulates human mouse motion and records MP4."""
import math
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "desktop"), str(ROOT / "backend")]

import pygame  # noqa: E402
from src.app import create_app  # noqa: E402
from src.features.scenario.application.session import session  # noqa: E402
from tardo_ui import filepicker  # noqa: E402
from tardo_ui.api import ApiClient  # noqa: E402
from tardo_ui.app import App  # noqa: E402
from tardo_ui.store import Store  # noqa: E402

from .human_cursor import HumanCursor  # noqa: E402
from .video_writer import Mp4Recorder  # noqa: E402

# Force the in-window Pygame FilePicker so file selection appears in the recording.
filepicker.choose_native = lambda last_dir=None: (False, None)


class FlaskTransport:
    """In-process transport calling the Flask app directly."""

    def __init__(self, client) -> None:
        self.client = client

    def request(self, method, path, body=None):
        res = self.client.open(path, method=method, json=body)
        return res.status_code, res.get_json() or {}


class TutorialDriver:
    """Drives the Pygame App with smooth cursor movement and records frames to MP4."""

    def __init__(self, output_mp4: Path, size=(1920, 1080), fps: int = 30) -> None:
        pygame.init()
        session.__init__()
        self.fps = fps
        self.dt_ms = round(1000 / fps)
        self.client = create_app().test_client()
        self.api = ApiClient(FlaskTransport(self.client))
        self.store = Store(self.api)
        self.window = pygame.Surface(size)
        self.app = App(self.store, self.window)
        self.t = 0
        self.cursor = HumanCursor((size[0] * 0.45, size[1] * 0.45))
        self.recorder = Mp4Recorder(output_mp4, size, fps=fps)
        self.store.refresh()
        self._step_frame()

    @property
    def hits(self) -> dict:
        return self.app.ui.hits

    def _to_win(self, pos: tuple[float, float]) -> tuple[int, int]:
        return (round(pos[0] * self.app.scale), round(pos[1] * self.app.scale))

    def _step_frame(self, *events, advance_ms: int = None) -> None:
        step = self.dt_ms if advance_ms is None else advance_ms
        self.t += step
        self.app.frame(events, now=self.t)
        self.cursor.step_ripple(step / 1000.0)
        # Draw cursor in window coordinates on top of the final rendered window surface
        win_cursor = HumanCursor(self._to_win(self.cursor.pos))
        win_cursor.ripple_t = self.cursor.ripple_t
        win_cursor.ripple_pos = self._to_win(self.cursor.ripple_pos)
        win_cursor.draw(self.window)
        self.recorder.write_surface(self.window)

    def pause(self, seconds: float) -> None:
        """Hold the current view for explanatory pacing while recording."""
        frames = max(1, round(seconds * self.fps))
        for _ in range(frames):
            self._step_frame()

    def move_to_pos(self, target: tuple[float, float], duration: float = 0.65) -> None:
        """Move cursor smoothly to a logical canvas coordinate."""
        dist = math.hypot(target[0] - self.cursor.x, target[1] - self.cursor.y)
        if duration <= 0:
            duration = max(0.3, min(1.0, dist / 900.0))
        steps = max(4, round(duration * self.fps))
        for nx, ny in self.cursor.path_to(target, steps):
            self.cursor.x, self.cursor.y = nx, ny
            ev = pygame.event.Event(
                pygame.MOUSEMOTION, pos=self._to_win((nx, ny)), rel=(0, 0), buttons=(0, 0, 0)
            )
            self._step_frame(ev)

    def move_to(self, key: str, duration: float = 0.65) -> tuple[float, float]:
        """Move cursor smoothly to the center of a registered UI hit key."""
        assert key in self.hits, f"Botón «{key}» no encontrado; disponibles: {sorted(self.hits)}"
        target = self.hits[key].center
        self.move_to_pos(target, duration=duration)
        return target

    def click(self, key: str, move_s: float = 0.6, pause_after: float = 0.8) -> None:
        """Move smoothly to a UI element, click with ripple, and pause."""
        target = self.move_to(key, duration=move_s)
        self.click_at(target, move_s=0.0, pause_after=pause_after)

    def click_at(self, pos: tuple[float, float], move_s: float = 0.6, pause_after: float = 0.8) -> None:
        """Move smoothly to coordinates, click, and pause."""
        if move_s > 0.0:
            self.move_to_pos(pos, duration=move_s)
        wpos = self._to_win(pos)
        self.cursor.trigger_click()
        self._step_frame(
            pygame.event.Event(pygame.MOUSEMOTION, pos=wpos, rel=(0, 0), buttons=(0, 0, 0)),
            pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=wpos, button=1),
        )
        self._step_frame(
            pygame.event.Event(pygame.MOUSEMOTION, pos=wpos, rel=(0, 0), buttons=(0, 0, 0)),
            pygame.event.Event(pygame.MOUSEBUTTONUP, pos=wpos, button=1),
        )
        if pause_after > 0:
            self.pause(pause_after)

    def hover_area(self, rel_pos: tuple[float, float], duration: float = 0.7, pause: float = 1.2) -> None:
        """Move to a relative (0..1, 0..1) logical canvas position to point at info."""
        cw, ch = self.app.canvas.get_size()
        self.move_to_pos((cw * rel_pos[0], ch * rel_pos[1]), duration=duration)
        self.pause(pause)

    def close(self) -> None:
        """Close recorder and release video resources."""
        self.recorder.close()
