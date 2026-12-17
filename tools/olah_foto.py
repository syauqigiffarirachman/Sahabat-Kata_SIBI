"""Pasang foto tangan buatan sendiri untuk satu huruf.

    python tools/olah_foto.py foto_T.jpg T

Dipakai untuk huruf yang bentuk SIBI-nya belum ada fotonya (misal T). Cara memotret:
tiru bentuk tangan di Kamus SIBI (pkplk.kemendikdasmen.go.id/sibi/kosakata), latar
polos terang (tembok putih), cahaya dari depan, tangan di tengah foto.

Skrip ini menghapus latar, memotong di sekitar tangan, lalu menyimpan WebP transparan
512x512 ke static/hands/foto/<HURUF>.webp (foto lama disimpan di foto/asli/).
Penghapus latar: rembg bila terpasang (pip install rembg), selain itu OpenCV GrabCut.
Setelah itu jalankan tools/build_mobile.py (HP) dan tools/build_mobile.py --web (web).
"""

import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FOTO = ROOT / "static" / "hands" / "foto"
UKURAN = 512


def hapus_latar(im: Image.Image) -> Image.Image:
    try:
        from rembg import remove  # type: ignore
        return remove(im).convert("RGBA")
    except ImportError:
        pass
    import cv2
    bgr = cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2BGR)
    h, w = bgr.shape[:2]
    mask = np.zeros((h, w), np.uint8)
    rect = (int(w * 0.04), int(h * 0.04), int(w * 0.92), int(h * 0.96))
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(bgr, mask, rect, bg, fg, 6, cv2.GC_INIT_WITH_RECT)
    alpha = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    alpha = cv2.GaussianBlur(alpha, (5, 5), 0)
    rgba = np.dstack([np.array(im.convert("RGB")), alpha])
    return Image.fromarray(rgba, "RGBA")


def main():
    if len(sys.argv) != 3 or len(sys.argv[2]) != 1 or not sys.argv[2].isalpha():
        raise SystemExit("Pemakaian: python tools/olah_foto.py <file foto> <HURUF>")
    sumber, huruf = Path(sys.argv[1]), sys.argv[2].upper()
    im = Image.open(sumber)
    im.thumbnail((1600, 1600))
    tangan = hapus_latar(im)
    kotak = tangan.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    if not kotak:
        raise SystemExit("Tangan tidak ditemukan. Coba foto dengan latar polos yang terang.")
    tangan = tangan.crop(kotak)
    tangan.thumbnail((UKURAN - 56, UKURAN - 28), Image.LANCZOS)
    kanvas = Image.new("RGBA", (UKURAN, UKURAN), (0, 0, 0, 0))
    # tangan rapat ke bawah (pergelangan di tepi bawah), di tengah mendatar
    kanvas.alpha_composite(tangan, ((UKURAN - tangan.width) // 2, UKURAN - 28 - tangan.height))

    tujuan = FOTO / f"{huruf}.webp"
    if tujuan.exists():
        (FOTO / "asli").mkdir(exist_ok=True)
        cadangan = FOTO / "asli" / f"{huruf}.webp"
        if not cadangan.exists():
            shutil.copy2(tujuan, cadangan)
    kanvas.save(tujuan, "WEBP", quality=90)
    print(f"Tersimpan: {tujuan}")
    print("Lalu jalankan: python tools/build_mobile.py  dan  python tools/build_mobile.py --web")


if __name__ == "__main__":
    main()
