"""Smooth human-like mouse cursor with cubic easing, subtle arc, and click ripple."""
import math
import pygame


def ease_in_out_cubic(t: float) -> float:
    """Smooth acceleration and deceleration curve in [0, 1]."""
    if t < 0.5:
        return 4.0 * t * t * t
    return 1.0 - ((-2.0 * t + 2.0) ** 3) / 2.0


class HumanCursor:
    """Tracks logical canvas coordinates and renders a crisp pointer + click ripple."""

    def __init__(self, start_pos=(680.0, 400.0)) -> None:
        self.x = float(start_pos[0])
        self.y = float(start_pos[1])
        self.ripple_t = 0.0
        self.ripple_pos = (self.x, self.y)

    @property
    def pos(self) -> tuple[float, float]:
        return (self.x, self.y)

    def trigger_click(self) -> None:
        """Start a visual click-ripple animation at the current cursor position."""
        self.ripple_t = 1.0
        self.ripple_pos = (self.x, self.y)

    def step_ripple(self, dt: float) -> None:
        """Advance click ripple fade-out."""
        if self.ripple_t > 0.0:
            self.ripple_t = max(0.0, self.ripple_t - dt * 2.4)

    def path_to(self, target: tuple[float, float], steps: int) -> list[tuple[float, float]]:
        """Generate smooth human-like points from current position to target."""
        x0, y0 = self.x, self.y
        x1, y1 = float(target[0]), float(target[1])
        dx, dy = x1 - x0, y1 - y0
        dist = math.hypot(dx, dy)
        if dist < 2.0 or steps <= 1:
            return [(x1, y1)]
        # Subtle perpendicular arc proportional to distance (capped for natural look)
        arc = min(28.0, dist * 0.08) * (1.0 if (dx + dy) >= 0 else -1.0)
        nx, ny = -dy / dist, dx / dist
        points = []
        for i in range(1, steps + 1):
            t = ease_in_out_cubic(i / steps)
            bulge = math.sin(math.pi * (i / steps)) * arc
            points.append((x0 + dx * t + nx * bulge, y0 + dy * t + ny * bulge))
        return points

    def draw(self, surface: pygame.Surface) -> None:
        """Draw expanding click ripple and a clean arrow cursor on the surface."""
        if self.ripple_t > 0.0:
            prog = 1.0 - self.ripple_t
            radius = int(6 + prog * 22)
            rx, ry = int(self.ripple_pos[0]), int(self.ripple_pos[1])
            color = (212, 146, 42)
            pygame.draw.circle(surface, color, (rx, ry), radius, 2)
        px, py = int(self.x), int(self.y)
        pts = [
            (px, py),
            (px, py + 22),
            (px + 5, py + 17),
            (px + 10, py + 26),
            (px + 13, py + 24),
            (px + 8, py + 15),
            (px + 15, py + 15),
        ]
        shadow = [(x + 2, y + 2) for x, y in pts]
        pygame.draw.polygon(surface, (20, 18, 16), shadow)
        pygame.draw.polygon(surface, (255, 255, 255), pts)
        pygame.draw.polygon(surface, (28, 25, 23), pts, 2)
