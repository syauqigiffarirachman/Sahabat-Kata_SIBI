"""Buat pola gerak isyarat kalimat dari video rekaman guru.

Masukan : static/video_kalimat/<nama>.mp4 (lihat PANDUAN_REKAM.md dan content.KAMUS_KALIMAT)
Keluaran: static/templat_kalimat.json, dipakai kamera aplikasi (mobile/www/kalimat.js)

Jalankan ulang setiap kali ada video guru baru atau yang diganti:
    python tools/buat_templat_kalimat.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from sibi import content  # noqa: E402
from sibi.core import kalimat_kamera as kk  # noqa: E402

VIDEO = ROOT / "static" / "video_kalimat"
KELUAR = ROOT / "static" / "templat_kalimat.json"


def landmark_video(path: Path):
    """Baca video pada kk.FPS frame/detik -> (daftar landmark per frame atau None, lebar, tinggi)."""
    import cv2
    import mediapipe as mp
    from mediapipe.tasks import python as mpp
    from mediapipe.tasks.python import vision

    from sibi.core.hand_detector import HandDetector

    model = HandDetector._resolve_model_path(None, None)  # type: ignore[arg-type]
    opsi = vision.HandLandmarkerOptions(
        base_options=mpp.BaseOptions(model_asset_path=model),
        running_mode=vision.RunningMode.VIDEO, num_hands=2,  # sama dengan kamera aplikasi
        min_hand_detection_confidence=0.6, min_hand_presence_confidence=0.5, min_tracking_confidence=0.5,
    )
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    lebar = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    tinggi = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    frames, i, berikut = [], 0, 0.0
    with vision.HandLandmarker.create_from_options(opsi) as det:
        while True:
            ok, bgr = cap.read()
            if not ok:
                break
            t = i / fps
            i += 1
            if t + 1e-9 < berikut:
                continue
            berikut += 1 / kk.FPS
            gambar = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
            hasil = det.detect_for_video(gambar, int(t * 1000))
            # pilih tangan berpergelangan paling kiri, sama dengan pilihTangan() di kalimat.js
            lm = min(hasil.hand_landmarks, key=lambda h: h[0].x) if hasil.hand_landmarks else None
            frames.append([[q.x, q.y, q.z] for q in lm] if lm else None)
    cap.release()
    return frames, lebar, tinggi


def contoh_gerak():
    """(teks, nama, landmark, lebar, tinggi) tiap contoh isyarat.

    Bila ada rekaman sumber (static/video_kalimat/sumber + daftar di tools/potong_video_kalimat.py),
    potongan diambil langsung dari video utuh; bila tidak, dari klip static/video_kalimat/<nama>.mp4.
    """
    import potong_video_kalimat as pv

    teks_dari = {nama: teks for teks, nama in content.KAMUS_KALIMAT}
    cache = {}
    sudah = set()
    for sumber, nama, a, b in list(pv.POTONGAN) + list(pv.CONTOH_TAMBAHAN):
        f = VIDEO / "sumber" / f"{sumber}.mp4"
        if nama not in teks_dari or not f.exists():
            continue
        if sumber not in cache:
            cache[sumber] = landmark_video(f)
        frames, w, h = cache[sumber]
        sudah.add(nama)
        yield teks_dari[nama], nama, frames[int(a * kk.FPS):int(b * kk.FPS) + 1], w, h
    for teks, nama in content.KAMUS_KALIMAT:
        f = VIDEO / f"{nama}.mp4"
        if nama in sudah:
            continue
        if not f.exists():
            print(f"  - {teks:<14} belum ada video ({f.relative_to(ROOT)})")
            continue
        yield (teks, nama, *landmark_video(f))


def main() -> int:
    sys.path.insert(0, str(ROOT / "tools"))
    pola, data = [], []
    for teks, nama, frames, w, h in contoh_gerak():
        u = kk.rapikan(kk.urutan_ciri(frames, w, h))
        terlihat = sum(x is not None for x in frames)
        if len(u) < 5:
            print(f"  ! {teks:<14} tangan kurang terlihat ({terlihat}/{len(frames)} frame); rekam ulang")
            continue
        print(f"  + {teks:<14} {len(u)} frame pola ({len(u) / kk.FPS:.1f} dtk), tangan terlihat {terlihat}/{len(frames)}")
        pola.append(u)
        data.append({"kata": teks.upper(), "teks": teks, "nama": nama})
    ambang = kk.kalibrasi(pola, [d["kata"] for d in data])
    for d, u, a in zip(data, pola, ambang):
        d.update({"ambang": a, "gerak": round(kk.total_gerak(u), 3),
                  "frames": [[round(v, 3) for v in c] for c in u]})
        print(f"    {d['teks']}: ambang {a}")
    KELUAR.write_text(json.dumps({"fps": kk.FPS, "kalimat": data}, separators=(",", ":")), encoding="utf-8")
    print(f"Selesai: {len(data)} pola -> {KELUAR.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
