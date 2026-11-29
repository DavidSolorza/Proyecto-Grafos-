"""Scenes 1 to 5 (Juan Sebastián) matching docs/guion_videotutorial_espanol.md."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def _load_via_picker(d, filename: str, use_examples_btn: bool = False) -> None:
    """Open the in-window FilePicker and select a JSON file with human motion."""
    d.click("Seleccionar archivo", move_s=0.7, pause_after=0.7)
    if use_examples_btn:
        d.click("ir:Ejemplos del proyecto", move_s=0.6, pause_after=0.6)
    d.click(f"fila:{filename}", move_s=0.65, pause_after=1.4)


def scene_01_arranque(d) -> None:
    """Escena 1: Presentación y arranque (Inicio vacío, Backend conectado)."""
    d.pause(1.2)
    d.hover_area((0.90, 0.05), duration=0.8, pause=1.4)  # Backend conectado
    d.hover_area((0.35, 0.35), duration=0.8, pause=1.8)  # Sin escenario cargado


def scene_02_carga_json(d, tmp_dir: Path) -> None:
    """Escena 2: Carga de escenario válido y rechazo de JSON inválido / dos bases."""
    bad = tmp_dir / "malo.json"
    bad.write_text("esto no es json", encoding="utf-8")
    raw = json.loads((DOCS / "escenario_general_p_tardo.json").read_text(encoding="utf-8"))
    for v in raw["graph_e"]["vertices"]:
        if v["type"] == "TRANSIT":
            v["type"] = "BASE"
            break
    (tmp_dir / "dos_bases.json").write_text(json.dumps(raw, indent=2), encoding="utf-8")

    d.pause(0.8)
    _load_via_picker(d, "escenario_general_p_tardo.json", use_examples_btn=True)
    d.hover_area((0.28, 0.45), duration=0.7, pause=1.2)  # Resumen del escenario
    d.hover_area((0.68, 0.45), duration=0.7, pause=1.3)  # Validaciones en verde

    d.app.last_dir = tmp_dir
    _load_via_picker(d, "malo.json", use_examples_btn=False)
    d.pause(1.4)
    _load_via_picker(d, "dos_bases.json", use_examples_btn=False)
    d.pause(1.6)


def scene_03_dos_grafos(d) -> None:
    """Escena 3: Los dos grafos (GE, GM, Ambas capas y selección de vértice)."""
    assert d.store.load_file(DOCS / "escenario_general_p_tardo.json")
    d.pause(0.8)
    d.click("tab:grafos", move_s=0.6, pause_after=1.2)
    d.click("Red elevada GE", move_s=0.6, pause_after=1.4)
    d.click("Laberinto GM", move_s=0.6, pause_after=1.4)
    d.click("Ambas capas", move_s=0.6, pause_after=1.2)
    d.click_at((420, 380), move_s=0.7, pause_after=1.6)  # Clic en zona de vértice


def scene_04_arbol_torres(d) -> None:
    """Escena 4: Árbol de expansión mínima y selección voraz de torres."""
    assert d.store.load_file(DOCS / "escenario_general_p_tardo.json")
    d.pause(0.6)
    d.click("tab:plan", move_s=0.6, pause_after=1.0)
    d.click("Calcular plan", move_s=0.65, pause_after=1.5)
    d.click("Árbol", move_s=0.55, pause_after=1.3)
    d.click("Árbol", move_s=0.45, pause_after=0.7)
    d.click("Radios", move_s=0.55, pause_after=1.4)
    d.hover_area((0.78, 0.45), duration=0.7, pause=1.4)  # Tabla de torres
    d.hover_area((0.78, 0.72), duration=0.7, pause=1.5)  # Paso a paso


def scene_05_puentes(d) -> None:
    """Escena 5: Transporte terrestre, desgaste/colapso de puente y reconstrucción."""
    assert d.store.load_file(DOCS / "escenario_puentes.json")
    d.pause(0.6)
    d.click("tab:plan", move_s=0.55, pause_after=0.7)
    d.click("Calcular plan", move_s=0.55, pause_after=1.0)
    d.click("tab:simulacion", move_s=0.6, pause_after=1.0)

    for _ in range(4):
        d.click("Infantería", move_s=0.35, pause_after=0.3)
    d.click("soldado:S1", move_s=0.45, pause_after=0.35)
    d.click("dest:V_C1", move_s=0.45, pause_after=0.35)
    d.click("medio:walk", move_s=0.45, pause_after=0.35)
    d.click("Enviar", move_s=0.45, pause_after=0.8)

    d.click("soldado:S2", move_s=0.45, pause_after=0.3)
    d.click("soldado:S3", move_s=0.4, pause_after=0.3)
    d.click("dest:V_C1", move_s=0.45, pause_after=0.35)
    d.click("medio:moto", move_s=0.45, pause_after=0.35)
    d.click("Enviar", move_s=0.45, pause_after=0.9)

    d.click("2x", move_s=0.5, pause_after=0.5)
    d.click("Iniciar", move_s=0.5, pause_after=0.3)
    for _ in range(int(21 * d.fps)):
        d._step_frame()
        if d.store.sim and d.store.sim.get("time", 0) >= 39.0:
            break
    d.click("Iniciar", move_s=0.5, pause_after=1.8)  # Pausar tras 38 s
