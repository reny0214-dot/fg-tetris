"""Convert FG_TETRIS (desktop pygame) into a pygbag-ready web build in ./web.

- wraps the top-level game loop in `async def main()` (required by pygbag)
- caches loaded/scaled images (original reloaded PNGs from disk every frame)
- converts WAV -> OGG and downsizes large PNGs to keep the download small
- renames the Korean-named font file to an ASCII name
"""
import ast
import re
import shutil
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "FG_TETRIS"
OUT = ROOT / "web"
MAX_IMG_W = 1200
FONT_OLD = "assets/fonts/a옛날사진관3.ttf"
FONT_NEW = "assets/fonts/main_font.ttf"


def transform_source(code: str) -> str:
    code = code.replace(FONT_OLD, FONT_NEW).replace(".wav", ".ogg")
    code = code.replace("clicked_checkbox_button.png", "clicked_checkbox.png")

    # image cache for draw_image
    code = code.replace(
        "    image = pygame.image.load(img_path)\n"
        "    image = pygame.transform.smoothscale(image, (width, height))\n",
        "    image = _scaled_image(img_path, int(width), int(height))\n",
    )
    cache = '''
_IMG_CACHE = {}
_SCALED_CACHE = {}


def _scaled_image(img_path, width, height):
    key = (img_path, width, height)
    img = _SCALED_CACHE.get(key)
    if img is None:
        base = _IMG_CACHE.get(img_path)
        if base is None:
            base = pygame.image.load(img_path).convert_alpha()
            _IMG_CACHE[img_path] = base
        img = pygame.transform.smoothscale(base, (max(1, width), max(1, height)))
        if len(_SCALED_CACHE) > 400:
            _SCALED_CACHE.clear()
        _SCALED_CACHE[key] = img
    return img

'''
    code = code.replace("# 이미지 화면에 띄우기", cache + "# 이미지 화면에 띄우기", 1)

    # leaderboard files may not exist (they are gitignored)
    code = code.replace(
        "initialize = True",
        "import os\nfor _lb in ('leaderboard.txt', 'leaderboard_hard.txt'):\n"
        "    if not os.path.exists(_lb):\n        open(_lb, 'w').close()\n\n"
        "initialize = True",
        1,
    )
    code = code.replace("import pygame\n", "import asyncio\nimport pygame\n", 1)

    # wrap the main loop in an async function
    lines = code.split("\n")
    start = lines.index("while not done:")
    end = max(i for i, l in enumerate(lines) if l.strip() == "pygame.quit()")
    loop_src = "\n".join(lines[start:end])
    tree = ast.parse(loop_src)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.add(node.id)
    body = ["    " + l if l.strip() else l for l in lines[start + 1:end]]
    new = (
        lines[:start]
        + ["async def main():"]
        + [f"    global {', '.join(sorted(names))}"]
        + ["    while not done:", "        await asyncio.sleep(0)"]
        + body
        + ["    pygame.quit()", "", "", "asyncio.run(main())", ""]
    )
    return "\n".join(new)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    code = (SRC / "FG_TETRIS.py").read_text(encoding="utf-8")
    new_code = transform_source(code)
    compile(new_code, "main.py", "exec")
    (OUT / "main.py").write_text(new_code, encoding="utf-8")
    shutil.copy(SRC / "mino.py", OUT / "mino.py")
    shutil.copy(SRC / "LICENSE", OUT / "LICENSE")

    refs = set(re.findall(r"[\"'](assets/[^\"']+\.(?:png|jpg|ttf|ogg))[\"']", new_code))
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    for ref in sorted(refs):
        dst = OUT / ref
        dst.parent.mkdir(parents=True, exist_ok=True)
        if ref == FONT_NEW:
            shutil.copy(SRC / FONT_OLD, dst)
        elif ref.endswith(".ogg"):
            src = SRC / ref.replace(".ogg", ".wav")
            is_music = src.stat().st_size > 1_000_000
            subprocess.run(
                [ffmpeg, "-y", "-loglevel", "error", "-i", str(src),
                 "-ac", "2" if is_music else "1", "-ar", "44100",
                 "-c:a", "libvorbis", "-q:a", "3" if is_music else "4", str(dst)],
                check=True,
            )
        elif (SRC / ref).exists():
            img = Image.open(SRC / ref)
            if img.width > MAX_IMG_W:
                h = round(img.height * MAX_IMG_W / img.width)
                img = img.resize((MAX_IMG_W, h), Image.LANCZOS)
            img.save(dst, optimize=True)
        else:
            print("missing asset:", ref, file=sys.stderr)
    total = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
    print(f"web build ready: {OUT} ({total / 1e6:.1f} MB, {len(refs)} assets)")


if __name__ == "__main__":
    main()
