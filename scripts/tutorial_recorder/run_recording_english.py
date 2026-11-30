"""CLI runner to record the 5 English presentation videos with exact durations."""
import argparse
import sys
from pathlib import Path

from .recorder_driver import ROOT, TutorialDriver
from .scenes_english_p1_p2 import scene_english_01_intro_graphs, scene_english_02_mst_greedy
from .scenes_english_p3_p4 import scene_english_03_combat_convoy, scene_english_04_bridges_helicopter
from .scenes_english_p5 import scene_english_05_complexity_endgame

OUT_DIR = ROOT / "videos"

PARTS = {
    1: ("english_part_01_intro_graphs.mp4", scene_english_01_intro_graphs, 150.0),      # 2:30
    2: ("english_part_02_mst_greedy.mp4", scene_english_02_mst_greedy, 78.0),          # 1:18
    3: ("english_part_03_combat_convoy.mp4", scene_english_03_combat_convoy, 85.0),    # 1:25
    4: ("english_part_04_bridges_helicopter.mp4", scene_english_04_bridges_helicopter, 22.0),  # 0:22
    5: ("english_part_05_complexity_endgame.mp4", scene_english_05_complexity_endgame, 138.0), # 2:18
}


def run_part(num: int, fps: int = 30) -> Path:
    """Record an English presentation part and pad exactly to target duration."""
    filename, fn, target_s = PARTS[num]
    out_path = OUT_DIR / filename
    driver = TutorialDriver(out_path, size=(1920, 1080), fps=fps)
    target_frames = round(target_s * fps)
    try:
        fn(driver, target_s=target_s)
        # Pad remaining frames to match exact speaker audio duration
        curr = driver.recorder.frame_count
        if curr < target_frames:
            for _ in range(target_frames - curr):
                driver._step_frame()
    finally:
        driver.close()

    total_s = driver.recorder.frame_count / fps
    m, s = divmod(round(total_s), 60)
    print(f"[OK] Part {num} -> {out_path.name} ({m:02d}:{s:02d} / {driver.recorder.frame_count} frames)")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Records the 5 English presentation videos.")
    parser.add_argument("--part", type=int, nargs="*", help="Part numbers to record (1 to 5)")
    parser.add_argument("--all", action="store_true", help="Record all 5 parts in sequence")
    parser.add_argument("--fps", type=int, default=30, help="Video frame rate (default 30)")
    args = parser.parse_args()

    targets = list(range(1, 6)) if args.all or not args.part else args.part
    for num in targets:
        if num not in PARTS:
            print(f"Error: Part {num} is invalid (expected 1..5)", file=sys.stderr)
            return 1
        run_part(num, fps=args.fps)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
