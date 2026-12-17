"""Sesuaikan foto abjad jari dengan Kamus SIBI resmi (pkplk.kemendikdasmen.go.id/sibi).

    python tools/foto_sibi.py

Foto di static/hands/foto/ berasal dari dataset abjad ASL. Sebagian besar huruf sama
bentuknya dengan SIBI, tetapi beberapa berbeda. Skrip ini membuat ulang huruf yang
bisa dibentuk dari foto yang sudah ada:

- G : di SIBI, telunjuk dan ibu jari sejajar mendatar ke samping (ada celah).
      Q di SIBI adalah bentuk G yang menghadap ke bawah, jadi G = foto Q diputar 90°.
- J : di SIBI, bentuk tangan I (kelingking tegak) lalu kelingking diayun melengkung.
      J = foto I + panah lengkung di atas kelingking.
- Z : telunjuk tegak lalu menggambar huruf Z di udara. Z = foto Z + jejak "Z" berpanah.

Foto asli disimpan di static/hands/foto/asli/ agar skrip bisa dijalankan berulang
kali tanpa menumpuk panah. Huruf T versi SIBI tidak bisa dibentuk dari foto yang ada;
gunakan tools/olah_foto.py untuk memasang foto T buatan sendiri.
"""

import math
import shutil
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
FOTO = ROOT / "static" / "hands" / "foto"
ASLI = FOTO / "asli"
UKURAN = 512
WARNA = (40, 44, 60, 255)  # abu gelap, seperti panah di Kamus SIBI
SKALA = 4  # gambar panah di kanvas 4x lalu diperkecil agar halus


def asli(huruf: str) -> Image.Image:
    """Foto asli (sebelum diubah skrip ini)."""
    ASLI.mkdir(parents=True, exist_ok=True)
    simpan = ASLI / f"{huruf}.webp"
    if not simpan.exists():
        shutil.copy2(FOTO / f"{huruf}.webp", simpan)
    return Image.open(simpan).convert("RGBA")


def ujung_atas(im: Image.Image) -> tuple[int, int]:
    """Titik paling atas tangan (ujung jari yang tegak)."""
    a = im.getchannel("A").point(lambda v: 255 if v > 128 else 0)
    kiri, atas, kanan, bawah = a.getbbox()
    xs = [x for x in range(kiri, kanan) if a.getpixel((x, atas + 3))]
    return (sum(xs) // len(xs), atas)


def kepala_panah(d: ImageDraw.ImageDraw, ujung, arah, panjang, tebal):
    sudut = math.atan2(arah[1], arah[0])
    pts = [ujung]
    for s in (sudut + math.radians(150), sudut - math.radians(150)):
        pts.append((ujung[0] + panjang * math.cos(s), ujung[1] + panjang * math.sin(s)))
    d.polygon(pts, fill=WARNA)


def tempel_panah(foto: Image.Image, gambar) -> Image.Image:
    lapis = Image.new("RGBA", (UKURAN * SKALA,) * 2, (0, 0, 0, 0))
    gambar(ImageDraw.Draw(lapis), SKALA)
    lapis = lapis.resize((UKURAN, UKURAN), Image.LANCZOS)
    return Image.alpha_composite(foto, lapis)


def kecilkan(foto: Image.Image, skala: float, geser_bawah: bool = True) -> Image.Image:
    """Perkecil tangan agar ada ruang untuk panah di atasnya."""
    kecil = foto.resize((int(UKURAN * skala),) * 2, Image.LANCZOS)
    kanvas = Image.new("RGBA", (UKURAN, UKURAN), (0, 0, 0, 0))
    x = (UKURAN - kecil.width) // 2
    y = UKURAN - kecil.height if geser_bawah else (UKURAN - kecil.height) // 2
    kanvas.alpha_composite(kecil, (x, y))
    return kanvas


def buat_g():
    q = asli("Q")
    g = q.rotate(-90, resample=Image.BICUBIC, expand=False)  # jari menunjuk ke kiri
    g.save(FOTO / "G.webp", "WEBP", quality=90)


def buat_j():
    i = kecilkan(asli("I"), 0.82)
    cx, cy = ujung_atas(i)

    def gambar(d, s):
        r = 62 * s
        tebal = 11 * s
        pusat = (cx * s, (cy + 50) * s)
        kotak = [pusat[0] - r, pusat[1] - r, pusat[0] + r, pusat[1] + r]
        # busur dari kiri-atas melewati atas ujung kelingking ke kanan (seperti ⤻)
        d.arc(kotak, start=195, end=320, fill=WARNA, width=tebal)
        akhir = math.radians(320)
        ujung = (pusat[0] + r * math.cos(akhir), pusat[1] + r * math.sin(akhir))
        arah = (-math.sin(akhir), math.cos(akhir))  # garis singgung searah jarum jam
        ujung = (ujung[0] + arah[0] * 8 * s, ujung[1] + arah[1] * 8 * s)
        kepala_panah(d, ujung, arah, 34 * s, tebal)

    tempel_panah(i, gambar).save(FOTO / "J.webp", "WEBP", quality=90)


def buat_z():
    z = kecilkan(asli("Z"), 0.82)
    cx, cy = ujung_atas(z)

    def gambar(d, s):
        tebal = 10 * s
        lebar, tinggi = 74, 58
        x0, y0 = cx + 20, cy - tinggi + 18  # di kanan-atas ujung telunjuk
        titik = [(x0, y0), (x0 + lebar, y0), (x0, y0 + tinggi), (x0 + lebar, y0 + tinggi)]
        titik = [(x * s, y * s) for x, y in titik]
        d.line(titik, fill=WARNA, width=tebal, joint="curve")
        for x, y in titik[:-1]:
            d.ellipse([x - tebal / 2, y - tebal / 2, x + tebal / 2, y + tebal / 2], fill=WARNA)
        ujung = (titik[-1][0] + 16 * s, titik[-1][1])
        kepala_panah(d, ujung, (1, 0), 32 * s, tebal)

    tempel_panah(z, gambar).save(FOTO / "Z.webp", "WEBP", quality=90)


def main():
    buat_g()
    buat_j()
    buat_z()
    print("Selesai: G, J, Z diperbarui di", FOTO)
    print("Lalu jalankan: python tools/build_mobile.py  dan  python tools/build_mobile.py --web")


if __name__ == "__main__":
    main()
