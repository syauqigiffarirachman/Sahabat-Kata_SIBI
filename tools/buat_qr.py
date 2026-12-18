"""Buat QR code unduh APK terbaru dan poster siap cetak.

    pip install "qrcode[pil]"
    python tools/buat_qr.py

QR mengarah ke alamat tetap di rilis "apk-terbaru" (SahabatKata.apk), yang diganti
GitHub Actions setiap build. Jadi QR ini cukup dibuat dan dicetak sekali.

Hasil:
- unduh/qr-apk.png        : QR saja (untuk ditempel di slide/dokumen)
- unduh/poster-unduh.png  : poster A5 berisi QR + langkah memasang
"""

from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "unduh"
URL = "https://github.com/syauqigiffarirachman/Sahabat-Kata_SIBI/releases/download/apk-terbaru/SahabatKata.apk"
URL_RILIS = "github.com/syauqigiffarirachman/Sahabat-Kata_SIBI/releases"

BIRU = (76, 111, 255)
UNGU = (123, 92, 255)
TEKS = (43, 45, 66)
REDUP = (107, 116, 153)
LATAR = (244, 246, 255)

FONT = Path("C:/Windows/Fonts")


def font(nama, ukuran):
    for f in (FONT / nama, Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")):
        if f.exists():
            return ImageFont.truetype(str(f), ukuran)
    return ImageFont.load_default(ukuran)


def buat_qr(px: int) -> Image.Image:
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, box_size=10)
    qr.add_data(URL)
    qr.make(fit=True)
    img = qr.make_image(fill_color=TEKS, back_color="white").convert("RGB")
    return img.resize((px, px), Image.NEAREST)


def tengah(d: ImageDraw.ImageDraw, y: int, teks: str, f, warna, lebar: int):
    w = d.textlength(teks, font=f)
    d.text(((lebar - w) / 2, y), teks, font=f, fill=warna)


def poster() -> Image.Image:
    W, H = 1240, 1748  # A5 tegak, 150 dpi
    img = Image.new("RGB", (W, H), LATAR)
    d = ImageDraw.Draw(img)

    # pita judul bergradasi biru -> ungu
    for y in range(300):
        t = y / 299
        warna = tuple(int(BIRU[i] + (UNGU[i] - BIRU[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=warna)
    tengah(d, 70, "Sahabat Kata", font("segoeuib.ttf", 104), "white", W)
    tengah(d, 200, "Belajar isyarat SIBI untuk anak Tuli", font("segoeui.ttf", 44), "white", W)

    # kartu QR
    k = 620
    x0, y0 = (W - k - 80) // 2, 360
    d.rounded_rectangle([x0, y0, x0 + k + 80, y0 + k + 80], radius=40, fill="white", outline=(228, 234, 255), width=4)
    img.paste(buat_qr(k), (x0 + 40, y0 + 40))

    tengah(d, 1090, "Pindai untuk mengunduh aplikasi Android", font("segoeuib.ttf", 46), TEKS, W)
    tengah(d, 1150, "Selalu versi terbaru · gratis · bisa dipakai tanpa internet", font("segoeui.ttf", 34), REDUP, W)

    langkah = [
        "1.  Buka kamera HP, arahkan ke QR, ketuk tautannya.",
        "2.  Unduh SahabatKata.apk, lalu buka filenya.",
        "3.  Bila diminta, izinkan \"Instal aplikasi tidak dikenal\".",
        "4.  Ketuk Instal. Untuk versi baru, ulangi saja langkah ini.",
    ]
    f = font("segoeui.ttf", 36)
    y = 1250
    for s in langkah:
        d.text((130, y), s, font=f, fill=TEKS)
        y += 64

    tengah(d, 1580, "Tanpa HP Android? Buka versi web:", font("segoeui.ttf", 30), REDUP, W)
    tengah(d, 1625, "syauqigiffarirachman.github.io/Sahabat-Kata_SIBI", font("segoeuib.ttf", 32), BIRU, W)
    tengah(d, 1680, URL_RILIS, font("segoeui.ttf", 24), REDUP, W)
    return img


def main():
    OUT.mkdir(exist_ok=True)
    buat_qr(800).save(OUT / "qr-apk.png", optimize=True)
    poster().save(OUT / "poster-unduh.png", optimize=True, dpi=(150, 150))
    print(f"QR dan poster disimpan di {OUT}")


if __name__ == "__main__":
    main()
