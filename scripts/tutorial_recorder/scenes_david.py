"""Scenes 6 to 9 (David Josué) matching docs/guion_videotutorial_espanol.md."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def _prep_scenario(d, filename: str) -> None:
    """Load scenario, compute defense plan, and open Simulation tab."""
    assert d.store.load_file(DOCS / filename)
    d.pause(0.5)
    d.click("tab:plan", move_s=0.5, pause_after=0.6)
    d.click("Calcular plan", move_s=0.5, pause_after=0.9)
    d.click("tab:simulacion", move_s=0.55, pause_after=1.0)


def scene_06_derrota(d) -> None:
    """Escena 6: Controles de simulación y derrota sin defensa."""
    _prep_scenario(d, "escenario_general_p_tardo.json")
    d.hover_area((0.30, 0.45), duration=0.7, pause=1.0)  # Mapa
    d.hover_area((0.75, 0.22), duration=0.7, pause=1.0)  # Presupuesto y compra
    d.hover_area((0.75, 0.55), duration=0.7, pause=1.0)  # Convoy
    d.hover_area((0.75, 0.80), duration=0.7, pause=1.0)  # Bitácora
    d.click("5x", move_s=0.5, pause_after=0.5)
    d.click("Iniciar", move_s=0.5, pause_after=0.2)
    for _ in range(int(12 * d.fps)):
        d._step_frame()
        if d.store.finished:
            break
    d.pause(2.2)


def scene_07_helicoptero_rechazos(d) -> None:
    """Escena 7: Helicóptero, reserva de presupuesto y rechazos de reglas."""
    _prep_scenario(d, "escenario_general_p_tardo.json")
    for _ in range(4):
        d.click("Infantería", move_s=0.35, pause_after=0.25)
    for sid in ("soldado:S1", "soldado:S2", "soldado:S3", "soldado:S4"):
        d.click(sid, move_s=0.35, pause_after=0.25)
    d.click("dest:V_C1", move_s=0.45, pause_after=0.35)
    d.click("medio:air", move_s=0.45, pause_after=0.4)
    d.click("Enviar", move_s=0.5, pause_after=1.4)

    for _ in range(3):
        d.click("+1 s", move_s=0.45, pause_after=1.2)

    d.click("Infantería", move_s=0.45, pause_after=0.4)
    d.click("soldado:S5", move_s=0.45, pause_after=0.35)
    d.click("dest:V_C1", move_s=0.45, pause_after=0.35)
    d.click("medio:walk", move_s=0.45, pause_after=0.35)
    d.click("Enviar", move_s=0.45, pause_after=1.6)  # Rechazo torre llena

    d.click("tab:plan", move_s=0.55, pause_after=0.8)
    d.click("Calcular plan", move_s=0.55, pause_after=1.8)  # Rechazo recalcular


def scene_08_convoy_ruta(d) -> None:
    """Escena 8: El convoy decide su ruta en Gran Ciudadela."""
    _prep_scenario(d, "escenario_gran_ciudadela.json")
    for _ in range(3):
        d.click("Francotirador", move_s=0.4, pause_after=0.3)
    for sid in ("soldado:S1", "soldado:S2", "soldado:S3"):
        d.click(sid, move_s=0.35, pause_after=0.25)
    d.click("dest:V_C1", move_s=0.45, pause_after=0.35)
    d.click("medio:air", move_s=0.45, pause_after=0.35)
    d.click("Enviar", move_s=0.5, pause_after=1.0)

    for _ in range(4):
        d.click("+1 s", move_s=0.45, pause_after=0.8)
    d.hover_area((0.75, 0.56), duration=0.65, pause=1.6)  # ¿Por qué ese camino?

    for _ in range(3):
        d.click("+1 s", move_s=0.45, pause_after=0.8)
    d.hover_area((0.75, 0.56), duration=0.65, pause=1.6)

    d.click("pestaña:corredores", move_s=0.55, pause_after=1.6)
    d.click("pestaña:bitacora", move_s=0.55, pause_after=1.6)


def scene_09_victoria(d) -> None:
    """Escena 9: Victoria por eliminación y cierre."""
    _prep_scenario(d, "escenario_general_p_tardo.json")
    d.click("Francotirador", move_s=0.45, pause_after=0.35)
    d.click("Francotirador", move_s=0.35, pause_after=0.35)
    d.click("soldado:S1", move_s=0.45, pause_after=0.3)
    d.click("soldado:S2", move_s=0.35, pause_after=0.3)
    d.click("dest:V_C1", move_s=0.45, pause_after=0.35)
    d.click("medio:moto", move_s=0.45, pause_after=0.35)
    d.click("Enviar", move_s=0.5, pause_after=0.9)

    d.click("5x", move_s=0.5, pause_after=0.4)
    d.click("Iniciar", move_s=0.5, pause_after=0.2)
    for _ in range(int(10 * d.fps)):
        d._step_frame()
        if d.store.finished:
            break
    d.hover_area((0.75, 0.80), duration=0.7, pause=2.2)  # Recorrer bitácora
