"""Builds media/gallery-preview.gif: the link-preview image for the gallery page (1200x630, three state loops side by side).
Usage: python3 src/media/make-gallery-preview.py [id id id]   (default: ga-2026-senate tx-2026-senate pa-2026-governor)
Reads each state's elections/<id>/media/<id>.mp4 (already rotated to open on the hex map), so run it after the state GIFs are built."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ids = sys.argv[1:] or ['ga-2026-senate', 'tx-2026-senate', 'pa-2026-governor']
assert len(ids) == 3, 'three states'
out_dir = os.path.join(ROOT, 'media'); os.makedirs(out_dir, exist_ok=True)
ins = []
for i in ids: ins += ['-i', os.path.join(ROOT, 'elections', i, 'media', i + '.mp4')]
graph = ';'.join('[%d:v]scale=400:500:flags=lanczos[v%d]' % (k, k) for k in range(3)) + ';[v0][v1][v2]hstack=inputs=3,pad=1200:630:0:65:color=0xfcfcfb'
out = os.path.join(out_dir, 'gallery-preview.gif')
subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', graph + ',split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle', '-r', '10', out])
print('wrote', out, os.path.getsize(out))
