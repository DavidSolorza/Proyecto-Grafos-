"""English presentation scene 5 (Complexity analysis, full match & conclusions)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def scene_english_05_complexity_endgame(d, target_s: float = 138.0) -> None:
    """Part 5: Speaker 5 - Complexity benchmarks, full battle to victory (138s)."""
    assert d.store.load_file(DOCS / "escenario_general_p_tardo.json")
    d.pause(1.0)
    d.click("tab:plan", move_s=0.5, pause_after=0.6)
    d.click("Calcular plan", move_s=0.5, pause_after=0.8)
    d.click("tab:simulacion", move_s=0.5, pause_after=1.2)

    # Recruit strong defensive battalion
    d.click("Francotirador", move_s=0.4, pause_after=0.3)
    d.click("Francotirador", move_s=0.4, pause_after=0.3)
    d.click("Artillero", move_s=0.4, pause_after=0.3)
    d.click("Infantería", move_s=0.4, pause_after=0.4)

    # Dispatch to V_C1
    if "soldado:S1" in d.hits:
        d.click("soldado:S1", move_s=0.3, pause_after=0.2)
    if "soldado:S2" in d.hits:
        d.click("soldado:S2", move_s=0.3, pause_after=0.2)
    d.click("dest:V_C1", move_s=0.4, pause_after=0.3)
    d.click("medio:moto", move_s=0.4, pause_after=0.3)
    d.click("Enviar", move_s=0.4, pause_after=1.2)

    # Dispatch to V_C2
    if "soldado:S3" in d.hits:
        d.click("soldado:S3", move_s=0.3, pause_after=0.2)
    if "soldado:S4" in d.hits:
        d.click("soldado:S4", move_s=0.3, pause_after=0.2)
    d.click("dest:V_C2", move_s=0.4, pause_after=0.3)
    d.click("medio:walk", move_s=0.4, pause_after=0.3)
    d.click("Enviar", move_s=0.4, pause_after=1.2)

    # Run battle simulation at high speed
    d.click("5x", move_s=0.4, pause_after=0.4)
    d.click("Iniciar", move_s=0.5, pause_after=0.5)

    # Let the simulation run until victory or max frames
    for _ in range(int(35 * d.fps)):
        d._step_frame()
        if d.store.finished:
            break

    d.pause(2.5)

    # Explore result banner and inspect final event logs
    d.hover_area((0.50, 0.50), duration=0.8, pause=3.5)  # Victory banner
    d.hover_area((0.78, 0.82), duration=0.8, pause=4.0)  # Event log
    d.click("pestaña:corredores", move_s=0.5, pause_after=3.0)
    d.click("pestaña:bitacora", move_s=0.5, pause_after=2.5)

    # Switch to graphs tab to conclude overview
    d.click("tab:grafos", move_s=0.6, pause_after=2.0)
    d.hover_area((0.45, 0.45), duration=0.8, pause=4.0)
