"""CLI runner to record Pygame tutorial scenes as separate MP4 blocks."""
import argparse
import shutil
import tempfile
from pathlib import Path

from .recorder_driver import ROOT, TutorialDriver
from .scenes_david import (
    scene_06_derrota,
    scene_07_helicoptero_rechazos,
    scene_08_convoy_ruta,
    scene_09_victoria,
)
from .scenes_juan import (
    scene_01_arranque,
    scene_02_carga_json,
    scene_03_dos_grafos,
    scene_04_arbol_torres,
    scene_05_puentes,
)

OUT_DIR = ROOT / "videos"


def run_scene(num: int, tmp_dir: Path) -> Path:
    """Record a single scene by number (1..9) and return the generated MP4 path."""
    names = {
        1: ("escena_01_arranque.mp4", scene_01_arranque),
        2: ("escena_02_carga_json.mp4", lambda d: scene_02_carga_json(d, tmp_dir)),
        3: ("escena_03_dos_grafos.mp4", scene_03_dos_grafos),
        4: ("escena_04_arbol_torres.mp4", scene_04_arbol_torres),
        5: ("escena_05_puentes.mp4", scene_05_puentes),
        6: ("escena_06_derrota.mp4", scene_06_derrota),
        7: ("escena_07_helicoptero_rechazos.mp4", scene_07_helicoptero_rechazos),
        8: ("escena_08_convoy_ruta.mp4", scene_08_convoy_ruta),
        9: ("escena_09_victoria.mp4", scene_09_victoria),
    }
    filename, fn = names[num]
    out_path = OUT_DIR / filename
    driver = TutorialDriver(out_path, size=(1920, 1080), fps=30)
    try:
        fn(driver)
    finally:
        driver.close()
    print(f"[OK] Escena {num} -> {out_path} ({driver.recorder.frame_count} frames)")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Graba escenas del tutorial Pygame en MP4.")
    parser.add_argument("--scene", type=int, nargs="*", help="Números de escena (1-9)")
    parser.add_argument("--all", action="store_true", help="Graba las 9 escenas")
    args = parser.parse_args()
    targets = list(range(1, 10)) if args.all or not args.scene else args.scene
    tmp_dir = Path(tempfile.mkdtemp(prefix="tardo_tutorial_"))
    try:
        for num in targets:
            run_scene(num, tmp_dir)
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
