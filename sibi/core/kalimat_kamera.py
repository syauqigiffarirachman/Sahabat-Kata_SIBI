"""Pengenal isyarat kalimat di kamera dengan mencocokkan gerak anak ke rekaman guru.

Bentuk dan gerak isyarat TIDAK ditebak di kode: polanya diambil dari video guru
(static/video_kalimat/<nama>.mp4) oleh tools/buat_templat_kalimat.py. Saat kamera berjalan,
urutan frame terakhir dibandingkan dengan tiap pola memakai DTW (Dynamic Time Warping),
sehingga isyarat yang lebih cepat/lambat dari guru tetap cocok.

Port JS: mobile/www/kalimat.js. Jaga keduanya tetap sejalan (angka & rumus sama).
"""

from __future__ import annotations

import math
from typing import List, Optional, Sequence, Tuple

FPS = 10            # frame per detik yang dipakai pola dan pengenal
BOBOT_GERAK = 0.5   # bobot arah gerak pergelangan terhadap bentuk tangan
DIAM = 0.06         # kecepatan (satuan panjang telapak / frame) di bawah ini dianggap diam
AMBANG_BAWAAN = 0.35  # ambang jarak bila belum bisa dikalibrasi dengan pola lain
AMBANG_MAKS = 0.45

Ciri = List[float]  # 40 bentuk tangan + arah gerak [ax, ay]


def arah(vx: float, vy: float) -> Tuple[float, float]:
    """Arah gerak yang tidak bergantung kecepatan: vektor satuan bila bergerak, mengecil ke 0 bila diam."""
    v = math.hypot(vx, vy)
    if v >= DIAM:
        return vx / v, vy / v
    return vx / DIAM, vy / DIAM


def titik_tangan(lm: Sequence[Sequence[float]], lebar: float, tinggi: float) -> Optional[Tuple[List[Tuple[float, float]], float]]:
    """21 landmark MediaPipe (x, y dalam 0..1) -> titik dicerminkan & dikoreksi rasio, panjang telapak."""
    if lm is None or len(lm) != 21 or tinggi <= 0:
        return None
    a = lebar / tinggi
    p = [((1.0 - q[0]) * a, q[1]) for q in lm]
    telapak = math.hypot(p[9][0] - p[0][0], p[9][1] - p[0][1])
    if telapak < 1e-6:
        return None
    return p, telapak


def bentuk(p: Sequence[Tuple[float, float]], telapak: float) -> List[float]:
    """20 titik relatif pergelangan dibagi panjang telapak -> 40 angka."""
    x0, y0 = p[0]
    out: List[float] = []
    for x, y in p[1:]:
        out += [(x - x0) / telapak, (y - y0) / telapak]
    return out


def urutan_ciri(frames: Sequence[Optional[Sequence[Sequence[float]]]], lebar: float, tinggi: float) -> List[Optional[Ciri]]:
    """Urutan landmark (None = tangan tidak terlihat) -> urutan ciri; arah gerak dari frame sebelumnya."""
    hasil: List[Optional[Ciri]] = []
    sebelum = None
    for lm in frames:
        t = titik_tangan(lm, lebar, tinggi) if lm is not None else None
        if t is None:
            hasil.append(None)
            sebelum = None
            continue
        p, telapak = t
        vx = vy = 0.0
        if sebelum is not None:
            vx = (p[0][0] - sebelum[0]) / telapak
            vy = (p[0][1] - sebelum[1]) / telapak
        hasil.append(bentuk(p, telapak) + list(arah(vx, vy)))
        sebelum = p[0]
    return hasil


def laju(c: Ciri) -> float:
    return math.hypot(c[40], c[41])


def rapikan(ciri: Sequence[Optional[Ciri]], tepi: int = 2, celah: int = 5) -> List[Ciri]:
    """Ambil potongan terpanjang, buang bagian diam di awal/akhir (sisakan `tepi`).

    Tangan yang hilang sebentar (<= `celah` frame, mis. dua tangan saling menutupi) dilewati,
    sama seperti kamera aplikasi (kalimat.js baru mengosongkan buffer setelah > 5 frame hilang).
    """
    terbaik: List[Ciri] = []
    kini: List[Ciri] = []
    hilang = 0
    for c in list(ciri) + [None] * (celah + 1):
        if c is None:
            hilang += 1
            if hilang > celah:
                if len(kini) > len(terbaik):
                    terbaik = kini
                kini = []
        else:
            hilang = 0
            kini.append(c)
    if not terbaik:
        return []
    gerak = [i for i, c in enumerate(terbaik) if laju(c) >= 0.999]
    if not gerak:
        return terbaik
    a = max(0, gerak[0] - tepi)
    b = min(len(terbaik), gerak[-1] + 1 + tepi)
    hasil = [list(c) for c in terbaik[a:b]]
    hasil[0][40] = hasil[0][41] = 0.0
    return hasil


def cerminkan(c: Ciri) -> Ciri:
    """Versi tangan kiri: balik sumbu x pada bentuk dan arah gerak."""
    out = list(c)
    for i in range(0, 40, 2):
        out[i] = -out[i]
    out[40] = -out[40]
    return out


def biaya(a: Ciri, b: Ciri) -> float:
    bentuk_beda = sum(abs(a[i] - b[i]) for i in range(40)) / 40
    return bentuk_beda + BOBOT_GERAK * math.hypot(a[40] - b[40], a[41] - b[41])


def jarak_akhir(pola: Sequence[Ciri], urutan: Sequence[Ciri]) -> float:
    """DTW sub-urutan: seberapa cocok pola berakhir TEPAT di frame terakhir `urutan` (dibagi panjang pola)."""
    m, n = len(pola), len(urutan)
    if not m or not n:
        return math.inf
    inf = math.inf
    sebelum = [0.0] * n  # baris "sebelum pola dimulai": boleh mulai di frame mana pun
    for i in range(m):
        kini = [inf] * n
        for j in range(n):
            c = biaya(pola[i], urutan[j])
            terbaik = sebelum[j]                      # pola maju, urutan diam
            if j > 0:
                terbaik = min(terbaik, kini[j - 1], sebelum[j - 1])
            kini[j] = c + terbaik
        sebelum = kini
    return sebelum[n - 1] / m


def jarak_penuh(a: Sequence[Ciri], b: Sequence[Ciri]) -> float:
    """DTW biasa (awal & akhir terikat), untuk kalibrasi antar-pola."""
    m, n = len(a), len(b)
    if not m or not n:
        return math.inf
    inf = math.inf
    D = [[inf] * (n + 1) for _ in range(m + 1)]
    D[0][0] = 0.0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            D[i][j] = biaya(a[i - 1], b[j - 1]) + min(D[i - 1][j], D[i][j - 1], D[i - 1][j - 1])
    return D[m][n] / max(m, n)


def kalibrasi(pola: Sequence[Sequence[Ciri]], kata: Optional[Sequence[str]] = None) -> List[float]:
    """Ambang tiap pola: 60% jarak ke pola kalimat LAIN yang paling mirip, dibatasi AMBANG_MAKS.

    `kata` (opsional) = kalimat tiap pola; beberapa contoh untuk kalimat yang sama tidak saling membatasi.
    """
    kata = list(kata) if kata is not None else list(range(len(pola)))
    ambang = []
    for i, a in enumerate(pola):
        beda = [b for j, b in enumerate(pola) if kata[j] != kata[i]]
        lain = [jarak_penuh(a, b) for b in beda] + [jarak_penuh(a, cerminkan_urutan(b)) for b in beda]
        ambang.append(round(min(AMBANG_MAKS, 0.6 * min(lain)) if lain else AMBANG_BAWAAN, 3))
    return ambang


def cerminkan_urutan(u: Sequence[Ciri]) -> List[Ciri]:
    return [cerminkan(c) for c in u]


def total_gerak(u: Sequence[Ciri]) -> float:
    return sum(laju(c) for c in u)


class PengenalKalimat:
    """Menerima satu frame per 1/FPS detik; mengembalikan (kata, jarak) saat sebuah kalimat selesai.

    Pola yang cocok tidak langsung dipakai: kamera menunggu tangan berhenti (atau turun dari
    layar), lalu memilih pola TERPANJANG yang cocok. Dengan begitu isyarat pendek tidak
    "memotong" isyarat lain yang lebih panjang yang kebetulan berawal dengan gerak serupa.
    """

    def __init__(self, templat: Sequence[dict]):
        self.templat = [dict(t, cermin=cerminkan_urutan(t["frames"])) for t in templat if t.get("frames")]
        self.maks = max((len(t["frames"]) for t in self.templat), default=0)
        self.buf: List[Ciri] = []
        self.hilang = 0
        self.jeda = 0
        self.kandidat: Optional[Tuple[str, float, int]] = None  # (kata, jarak, panjang pola)
        self.umur = 0
        self.diam = 0

    def _putuskan(self) -> Tuple[str, float]:
        kata, d, _m = self.kandidat  # type: ignore[misc]
        self.kandidat, self.umur, self.diam = None, 0, 0
        self.jeda = 8
        self.buf = []
        return kata, d

    def update(self, ciri: Optional[Ciri]) -> Optional[Tuple[str, float]]:
        if self.jeda > 0:
            self.jeda -= 1
            self.buf = []
            return None
        if ciri is None:
            self.hilang += 1
            if self.kandidat:
                return self._putuskan()
            if self.hilang > 5:
                self.buf = []
            return None
        self.hilang = 0
        self.buf.append(ciri)
        batas = int(self.maks * 1.6) + 2
        if len(self.buf) > batas:
            self.buf = self.buf[-batas:]
        for t in self.templat:
            m = len(t["frames"])
            if len(self.buf) < int(0.6 * m):
                continue
            akhir = self.buf[-int(1.6 * m):]
            if total_gerak(akhir) < 0.3 * t.get("gerak", 0):
                continue
            d = min(jarak_akhir(t["frames"], akhir), jarak_akhir(t["cermin"], akhir))
            if d <= t.get("ambang", AMBANG_BAWAAN) and (
                self.kandidat is None or (m, -d) > (self.kandidat[2], -self.kandidat[1])
            ):
                self.kandidat = (t["kata"], d, m)
        if self.kandidat:
            self.umur += 1
        self.diam = self.diam + 1 if laju(ciri) < 0.999 else 0
        if self.kandidat and (self.diam >= 2 or self.umur > int(1.2 * self.maks)):
            return self._putuskan()
        return None
