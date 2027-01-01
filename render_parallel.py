"""Render several slides at once.

    python render_parallel.py                  all slides, low quality
    python render_parallel.py -q h             all slides, high quality
    python render_parallel.py -j 6             six at a time
    python render_parallel.py 7 14             only slides 7 and 14
"""
import argparse
import glob
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def find_slides():
    slides = {}
    for path in sorted(glob.glob("s[0-9][0-9]_*.py")):
        with open(path, encoding="utf-8") as f:
            match = re.search(r"^class (S\d\d_\w+)", f.read(), re.M)
        if match:
            slides[int(path[1:3])] = (path, match.group(1))
    return slides


def render(path, scene, quality):
    start = time.time()
    # A separate media folder for each slide, so that two processes never
    # write the same LaTeX file at the same moment.
    command = [sys.executable, "-m", "manim_slides", "render", "--quality", quality,
               "--media_dir", os.path.join("media", scene), path, scene]
    os.makedirs("logs", exist_ok=True)
    log = os.path.join("logs", scene + ".log")
    with open(log, "w", encoding="utf-8") as out:
        code = subprocess.call(command, stdout=out, stderr=subprocess.STDOUT,
                               env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    return scene, code, time.time() - start, log


def main():
    parser = argparse.ArgumentParser(description="Render slides in parallel.")
    parser.add_argument("numbers", nargs="*", type=int, help="slide numbers (default: all)")
    parser.add_argument("-q", "--quality", default="l", choices=["l", "m", "h", "p", "k"])
    parser.add_argument("-j", "--jobs", type=int, default=max(1, (os.cpu_count() or 2) // 2),
                        help="slides rendered at once (default: half the logical processors)")
    args = parser.parse_args()

    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    slides = find_slides()
    wanted = args.numbers or sorted(slides)
    unknown = [n for n in wanted if n not in slides]
    if unknown:
        sys.exit(f"No such slide: {unknown}")

    print(f"Rendering {len(wanted)} slides, {args.jobs} at a time, quality {args.quality}")
    start, failed = time.time(), []
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        jobs = [pool.submit(render, *slides[n], args.quality) for n in wanted]
        for done, job in enumerate(as_completed(jobs), 1):
            scene, code, seconds, log = job.result()
            status = "ok" if code == 0 else "FAILED, see " + log
            print(f"[{done}/{len(wanted)}] {scene}: {status} ({seconds:.0f} s)", flush=True)
            if code != 0:
                failed.append(scene)
    print(f"Finished in {time.time() - start:.0f} s")
    if failed:
        sys.exit("Failed: " + ", ".join(sorted(failed)))


if __name__ == "__main__":
    main()
