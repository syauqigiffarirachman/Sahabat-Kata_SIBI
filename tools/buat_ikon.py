"""Ikon aplikasi dari maskot lebah poni (mobile/www/maskot/lebah-poni.webp) dengan palet aplikasi.

Android (adaptive icon): latar = gradien madu (drawable/ic_latar.xml), depan = maskot PNG per
kepadatan layar (mipmap-*/ic_maskot.png). Web: ikon.png (512) dipakai index.html.
Jalankan: python tools/buat_ikon.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "android" / "app" / "src" / "main" / "res"
MASKOT = ROOT / "mobile" / "www" / "maskot" / "lebah-poni.webp"
KEPADATAN = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
ATAS, BAWAH = (255, 248, 231), (255, 214, 120)  # --latar (krem) -> madu muda
TINGGI = 64 / 108  # tinggi maskot dibanding kanvas 108dp (yang terlihat di HP = 72dp tengah)


def depan(px):
    """Kanvas transparan px x px dengan maskot di tengah zona aman."""
    m = Image.open(MASKOT).convert("RGBA")
    m = m.crop(m.getbbox())
    h = round(px * TINGGI)
    m = m.resize((round(m.width * h / m.height), h), Image.LANCZOS)
    kan = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    kan.alpha_composite(m, ((px - m.width) // 2, (px - m.height) // 2 + round(px * 0.02)))
    return kan


def latar(px):
    g = Image.new("RGBA", (px, px))
    d = ImageDraw.Draw(g)
    for y in range(px):
        t = y / (px - 1)
        d.line([(0, y), (px, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(ATAS, BAWAH)) + (255,))
    return g


def terlihat(img):
    """Potong ke 72dp tengah (bagian adaptive icon yang tampil), untuk ikon web & ikon lama."""
    v = round(img.width * 18 / 108)
    return img.crop((v, v, img.width - v, img.height - v))


def lingkaran(img):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, img.width - 1, img.height - 1], fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(img, mask=mask)
    return out


def main():
    for nama, k in KEPADATAN.items():
        d = RES / f"mipmap-{nama}"
        d.mkdir(parents=True, exist_ok=True)
        # minSdk 26: selalu adaptive icon, jadi cukup gambar depan per kepadatan
        depan(round(108 * k)).save(d / "ic_maskot.png", optimize=True)
    web = latar(768); web.alpha_composite(depan(768))
    web = terlihat(web).resize((512, 512), Image.LANCZOS)
    for tujuan in (ROOT / "mobile" / "www", ROOT / "docs"):
        web.save(tujuan / "ikon.png", optimize=True)
    print("Ikon siap.")


if __name__ == "__main__":
    main()
