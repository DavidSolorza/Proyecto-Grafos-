"""English presentation scenes 3 & 4 (Combat, Convoy, Bridges & Helicopters)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def _prep_scenario(d, filename: str) -> None:
    assert d.store.load_file(DOCS / filename)
    d.pause(0.8)
    d.click("tab:plan", move_s=0.5, pause_after=0.6)
    d.click("Calcular plan", move_s=0.5, pause_after=0.8)
    d.click("tab:simulacion", move_s=0.5, pause_after=1.2)


def scene_english_03_combat_convoy(d, target_s: float = 85.0) -> None:
    """Part 3: Speaker 3 - Ballistic combat, 3-slot towers, reactive convoy (85s)."""
    _prep_scenario(d, "escenario_gran_ciudadela.json")
    d.hover_area((0.78, 0.22), duration=0.8, pause=2.0)  # Budget & recruit

    # Buy units
    d.click("Infantería", move_s=0.4, pause_after=0.3)
    d.click("Infantería", move_s=0.4, pause_after=0.3)
    d.click("Francotirador", move_s=0.4, pause_after=0.3)
    d.click("Francotirador", move_s=0.4, pause_after=0.3)
    d.click("Artillero", move_s=0.4, pause_after=0.5)

    # Dispatch to first tower to show 3-slot capacity
    first_tw = d.store.tower_ids[0]
    for sid in ("soldado:S1", "soldado:S2", "soldado:S3"):
        if sid in d.hits:
            d.click(sid, move_s=0.3, pause_after=0.2)
    d.click(f"dest:{first_tw}", move_s=0.4, pause_after=0.3)
    d.click("medio:moto", move_s=0.4, pause_after=0.3)
    d.click("Enviar", move_s=0.4, pause_after=1.5)

    # Start discrete clock & advance
    d.click("2x", move_s=0.4, pause_after=0.4)
    d.click("Iniciar", move_s=0.5, pause_after=0.5)
    for _ in range(int(8 * d.fps)):
        d._step_frame()

    # Toggle to pause
    d.click("Iniciar", move_s=0.4, pause_after=1.0)
    d.hover_area((0.40, 0.45), duration=0.8, pause=3.0)  # Range & ballistic elevation
    d.click("pestaña:corredores", move_s=0.5, pause_after=2.5)  # Corridor danger
    d.click("pestaña:bitacora", move_s=0.5, pause_after=2.0)  # Combat explanations

    # Resume combat
    d.click("Iniciar", move_s=0.4, pause_after=0.5)
    for _ in range(int(12 * d.fps)):
        d._step_frame()
        if d.store.finished:
            break
    d.pause(2.0)


def scene_english_04_bridges_helicopter(d, target_s: float = 22.0) -> None:
    """Part 4: Speaker 4 - Bridge wear, collapse, repair crew & helicopter (22s)."""
    _prep_scenario(d, "escenario_puentes.json")
    for _ in range(3):
        d.click("Infantería", move_s=0.3, pause_after=0.15)
    for sid in ("soldado:S1", "soldado:S2"):
        if sid in d.hits:
            d.click(sid, move_s=0.25, pause_after=0.15)
    d.click("dest:V_C1", move_s=0.3, pause_after=0.2)
    d.click("medio:moto", move_s=0.3, pause_after=0.2)
    d.click("Enviar", move_s=0.3, pause_after=0.8)

    # Advance clock to show bridge wear & collapse
    for _ in range(3):
        d.click("+1 s", move_s=0.3, pause_after=0.5)
    d.hover_area((0.35, 0.50), duration=0.6, pause=1.2)  # Collapsed bridge & repair

    # Helicopter surplus transfer
    if "soldado:S3" in d.hits:
        d.click("soldado:S3", move_s=0.3, pause_after=0.2)
        d.click("dest:V_C1", move_s=0.3, pause_after=0.2)
        d.click("medio:air", move_s=0.3, pause_after=0.2)
        d.click("Enviar", move_s=0.3, pause_after=1.0)
    d.pause(1.5)
