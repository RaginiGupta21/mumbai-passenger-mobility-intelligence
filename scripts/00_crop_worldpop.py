"""Optional step 0: download the WorldPop India population-density raster and crop it to Greater Mumbai.

The cropped file (a few KB) is already in the repository, so you only need this to recreate it.
Source: WorldPop, 1 km population density for India, 2020 (CC BY 4.0), as redistributed in
github.com/yashveeeeeeer/india-geodata (release 'remote-sensing/population-density').
Needs: pip install rasterio
"""
import sys, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rasterio
from rasterio.windows import from_bounds
from src.config import WORLDPOP_FILE

URL = "https://github.com/yashveeeeeeer/india-geodata/releases/download/remote-sensing%2Fpopulation-density/ind_pd_2020_1km.tif"
BOUNDS = (72.70, 18.85, 73.15, 19.40)          # left, bottom, right, top: Greater Mumbai plus a margin

tmp = WORLDPOP_FILE.parent / "_india_full.tif"
WORLDPOP_FILE.parent.mkdir(parents=True, exist_ok=True)
print("downloading (about 17 MB)..."); urllib.request.urlretrieve(URL, tmp)
with rasterio.open(tmp) as src:
    win = from_bounds(*BOUNDS, transform=src.transform).round_offsets().round_lengths()
    data = src.read(1, window=win); prof = src.profile.copy()
    prof.update(width=win.width, height=win.height, transform=src.window_transform(win), compress="deflate")
    with rasterio.open(WORLDPOP_FILE, "w", **prof) as dst:
        dst.write(data, 1)
tmp.unlink()
print("wrote", WORLDPOP_FILE, f"({WORLDPOP_FILE.stat().st_size / 1e3:.0f} KB)", "pixels:", data.shape)
