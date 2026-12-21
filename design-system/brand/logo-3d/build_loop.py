"""The transparent loop the app shows while lojo redrafts: smile, grin, oh, neutral, sad, surprised, laugh, smirk.

  python3 design-system/brand/logo-3d/build_loop.py      (needs Pillow)

Writes prototype/assets/lojo-3d-loop.webp and lojo-3d-still.webp (shown when motion is reduced).
"""
import glob, os, subprocess, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'prototype', 'assets'))
BLENDER = os.environ.get('BLENDER', '/Applications/Blender.app/Contents/MacOS/Blender')
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([BLENDER, '-b', '--factory-startup', '--python-exit-code', '1', '-P', os.path.join(HERE, 'build_logo.py'), '--', 'loop', tmp], check=True, stdout=subprocess.DEVNULL)
    fr = [Image.open(f).convert('RGBA') for f in sorted(glob.glob(tmp + '/f*.png'))]
    fr[0].save(os.path.join(DEST, 'lojo-3d-loop.webp'), save_all=True, append_images=fr[1:], duration=42, loop=0, quality=80, method=6)
    fr[0].save(os.path.join(DEST, 'lojo-3d-still.webp'), quality=88, method=6)
    print(len(fr), 'frames')
