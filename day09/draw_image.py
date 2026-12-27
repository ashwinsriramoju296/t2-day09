"""Build the day-09 Instagram asset (1080x1350 JPEG).

Source: image generated via the image-generation tool (night superyacht exterior).
This script crops the generated 880x1184 (3:4) frame to a 4:5 ratio and upscales to
1080x1350, then saves as JPEG. No flat colour: the source is a full rendered scene.
"""
import urllib.request
from PIL import Image

SRC_URL = "https://www.codebuff.com/api/v1/generate-image/81300f9b-e21f-4c48-9d53-9e934eb4ba8e.jpg"
OUT = "superyacht-night-1080x1350.jpg"

# Download generated source
urllib.request.urlretrieve(SRC_URL, "/tmp/day09_src.jpg")
im = Image.open("/tmp/day09_src.jpg").convert("RGB")
w, h = im.size  # 880 x 1184

# Crop to 4:5 (target aspect 0.8). Current is taller, so crop height.
target_aspect = 1080 / 1350  # 0.8
new_h = int(w / target_aspect)  # 1100
top = (h - new_h) // 2
im = im.crop((0, top, w, top + new_h))

# Upscale to final 1080x1350
im = im.resize((1080, 1350), Image.LANCZOS)
im.save(OUT, "JPEG", quality=92, optimize=True)
print("saved", OUT, im.size)
