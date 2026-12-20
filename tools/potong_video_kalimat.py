"""Potong video rekaman guru (beberapa kalimat dalam satu video) menjadi satu klip per kalimat.

Sumber : static/video_kalimat/sumber/*.mp4 (rekaman asli, tidak ikut ke aplikasi)
Keluaran: static/video_kalimat/<nama>.mp4 (H.264, tanpa suara, rasio 4:3 seperti kartu Kamus)

Batas kalimat diambil dari jeda saat tangan guru turun keluar layar (dicek dengan MediaPipe
dan dicocokkan dengan ucapan guru di rekaman). Butuh PyAV dengan libx264: pip install av
Lalu jalankan: python tools/buat_templat_kalimat.py (pola kamera dibuat dari video SUMBER
memakai daftar POTONGAN + CONTOH_TAMBAHAN di bawah, agar sama persis dengan gambar kamera utuh).
"""
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "static" / "video_kalimat"

# (sumber, nama klip, mulai detik, selesai detik) - batas ada di jeda tanpa tangan
POTONGAN = [
    ("perkenalan", "nama_saya", 0.0, 2.6),
    ("perkenalan", "alamat_saya", 2.9, 5.7),
    ("perkenalan", "hobi_saya", 5.75, 8.6),
    ("perkenalan", "kelas_saya", 8.7, 11.6),
    ("sopan_santun", "tolong", 0.9, 3.5),
    ("sopan_santun", "terima_kasih", 3.7, 6.5),
    ("sopan_santun", "sama_sama", 6.6, 9.5),
    ("sopan_santun", "maaf", 9.8, 12.4),
]
# Contoh gerak tambahan untuk kamera saja (tidak dijadikan klip Kamus): (sumber, nama, mulai, selesai)
CONTOH_TAMBAHAN = [
    ("perkenalan", "terima_kasih", 11.6, 14.4),
]


def potong(sumber: Path, keluar: Path, mulai: float, selesai: float, tinggi: int = 360) -> None:
    import av  # hanya dibutuhkan untuk memotong; buat_templat_kalimat.py cukup membaca daftar di atas

    with av.open(str(sumber)) as inp:
        vs = inp.streams.video[0]
        w0, h0 = vs.codec_context.width, vs.codec_context.height
        lebar_4_3 = round(h0 * 4 / 3) // 2 * 2
        x0 = (w0 - lebar_4_3) // 2
        out_w = round(tinggi * 4 / 3) // 2 * 2
        with av.open(str(keluar), "w", options={"movflags": "+faststart"}) as out:
            os_ = out.add_stream("libx264", rate=30)
            cc = os_.codec_context
            cc.width, cc.height, cc.pix_fmt = out_w, tinggi, "yuv420p"
            cc.options = {"crf": "25", "preset": "slow", "profile": "main"}
            cc.time_base = Fraction(1, 30)
            n = 0
            for fr in inp.decode(vs):
                t = float(fr.pts * vs.time_base)
                if t < mulai:
                    continue
                if t > selesai:
                    break
                img = fr.to_image().crop((x0, 0, x0 + lebar_4_3, h0)).resize((out_w, tinggi))
                baru = av.VideoFrame.from_image(img).reformat(format="yuv420p")
                baru.pts = round((t - mulai) * 30)
                if baru.pts < n:
                    continue
                n = baru.pts + 1
                for p in os_.encode(baru):
                    out.mux(p)
            for p in os_.encode():
                out.mux(p)


def main() -> None:
    for sumber, nama, a, b in POTONGAN:
        f = DIR / f"{nama}.mp4"
        potong(DIR / "sumber" / f"{sumber}.mp4", f, a, b)
        print(f"  {nama:<14} {b - a:.1f} dtk  {f.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
