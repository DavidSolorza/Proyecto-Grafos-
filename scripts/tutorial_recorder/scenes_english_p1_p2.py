"""English presentation scenes 1 & 2 (Introduction, Graphs, MST & Greedy)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def _load_file(d, filename: str) -> None:
    d.click("Seleccionar archivo", move_s=0.65, pause_after=0.7)
    d.click("ir:Ejemplos del proyecto", move_s=0.6, pause_after=0.6)
    d.click(f"fila:{filename}", move_s=0.65, pause_after=1.5)


def scene_english_01_intro_graphs(d, target_s: float = 150.0) -> None:
    """Part 1: Speaker 1 - Intro, empty start, dual graph independence (150s)."""
    d.pause(2.0)
    d.hover_area((0.88, 0.05), duration=0.8, pause=2.5)  # Backend status
    d.hover_area((0.35, 0.35), duration=0.8, pause=3.0)  # Empty start notice

    _load_file(d, "escenario_general_p_tardo.json")
    d.hover_area((0.28, 0.45), duration=0.8, pause=4.0)  # Scenario metadata
    d.hover_area((0.68, 0.45), duration=0.8, pause=4.5)  # Validations

    d.click("tab:grafos", move_s=0.6, pause_after=2.0)
    d.hover_area((0.40, 0.45), duration=0.8, pause=4.0)  # Dual-graph map

    # Explore GE (Elevated infrastructure)
    d.click("Red elevada GE", move_s=0.6, pause_after=3.0)
    d.hover_area((0.35, 0.35), duration=0.8, pause=4.0)
    d.hover_area((0.45, 0.55), duration=0.8, pause=4.0)

    # Explore GM (Subterranean labyrinth)
    d.click("Laberinto GM", move_s=0.6, pause_after=3.0)
    d.hover_area((0.20, 0.25), duration=0.8, pause=4.0)  # Entry
    d.hover_area((0.55, 0.42), duration=0.8, pause=4.0)  # Intersections
    d.hover_area((0.85, 0.25), duration=0.8, pause=4.0)  # Exit

    # Both layers & initial path
    d.click("Ambas capas", move_s=0.6, pause_after=3.0)
    if "Camino inicial" in d.hits:
        d.click("Camino inicial", move_s=0.6, pause_after=3.5)
    d.hover_area((0.45, 0.40), duration=0.9, pause=5.0)

    d.click("tab:inicio", move_s=0.6, pause_after=3.0)
    d.hover_area((0.50, 0.50), duration=0.8, pause=4.0)


def scene_english_02_mst_greedy(d, target_s: float = 78.0) -> None:
    """Part 2: Speaker 2 - Kruskal MST & Greedy Tower Optimization formula (78s)."""
    assert d.store.load_file(DOCS / "escenario_general_p_tardo.json")
    d.pause(1.5)
    d.click("tab:plan", move_s=0.6, pause_after=2.0)
    d.hover_area((0.78, 0.25), duration=0.8, pause=2.5)  # Plan panel

    d.click("Calcular plan", move_s=0.65, pause_after=3.5)  # Kruskal & Greedy
    d.hover_area((0.78, 0.40), duration=0.8, pause=4.0)  # Metrics

    # Toggle MST TE layer
    d.click("Árbol", move_s=0.6, pause_after=3.5)
    d.hover_area((0.35, 0.45), duration=0.8, pause=4.5)  # Cyan edges

    # Toggle Surveillance radii Rv
    d.click("Radios", move_s=0.6, pause_after=3.5)
    d.hover_area((0.42, 0.38), duration=0.8, pause=4.5)  # Radii circles

    # Inspect greedy candidates and formula explanation
    d.hover_area((0.78, 0.65), duration=0.8, pause=4.0)  # Towers table
    d.hover_area((0.78, 0.85), duration=0.8, pause=4.0)  # Step by step details
    d.pause(3.0)
