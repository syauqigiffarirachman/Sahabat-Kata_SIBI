"""Buat foto gerak bibir f/v dari foto "e": bibir bawah dinaikkan menyentuh gigi atas.

    python tools/buat_foto_fv.py static/bibir/e.webp static/bibir/fv.webp

Generator gambar AI gagal membuat bentuk f/v, jadi foto ini dibuat dengan warp lokal:
baris di bawah tepi gigi atas (y=191) digeser ke atas 32 px, memudar ke dagu dan ke
sudut mulut, lalu sambungannya dihaluskan.
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
H, W, _ = im.shape
Y0, GESER, Y_AKHIR = 191, 32, 345
ys = np.arange(H, dtype=np.float32)
geser = np.where(ys < Y0, 0.0, np.where(ys < 265, GESER, GESER * np.clip((Y_AKHIR - ys) / (Y_AKHIR - 265), 0, 1)))
sumber_y = np.clip(ys + geser, 0, H - 1)
# hanya di area mulut-dagu (lebar mulut), memudar ke samping agar pipi tidak terdistorsi
xs = np.arange(W, dtype=np.float32)
bobot_x = np.clip((100 - np.abs(xs - W / 2)) / 22, 0, 1)  # 1 untuk |dx|<=78, 0 di luar sudut mulut
sy = ys[:, None] + (sumber_y - ys)[:, None] * bobot_x[None, :]
y0 = np.floor(sy).astype(int); y1 = np.clip(y0 + 1, 0, H - 1); t = (sy - y0)[..., None]
X = np.broadcast_to(np.arange(W), (H, W))
hasil = im[y0, X] * (1 - t) + im[y1, X] * t
# bayangan tipis di tempat gigi atas menekan bibir bawah
bayang = np.zeros((H, W), np.float32)
bayang[Y0:Y0 + 4, :] = np.linspace(0.25, 0, 4)[:, None]
bayang = np.asarray(Image.fromarray((bayang * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))) / 255.0
bayang *= bobot_x[None, :] ** 2
hasil *= (1 - bayang[..., None])
# haluskan sambungan: blur vertikal kecil di sekitar garis potong, hanya di lebar mulut
img = Image.fromarray(np.clip(hasil, 0, 255).astype(np.uint8))
halus = np.asarray(img.filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)
m = np.zeros((H, W), np.float32)
m[Y0 - 3:Y0 + 4, :] = np.array([0.3, 0.6, 0.9, 1, 0.9, 0.6, 0.3])[:, None]
m *= bobot_x[None, :]
hasil = hasil * (1 - m[..., None]) + halus * m[..., None]
Image.fromarray(np.clip(hasil, 0, 255).astype(np.uint8)).save(out, "WEBP", quality=86)
