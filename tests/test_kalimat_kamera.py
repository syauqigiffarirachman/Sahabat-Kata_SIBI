"""Pengujian pengenal isyarat kalimat (pola dari video guru + DTW) dengan gerak tangan sintetis."""

import json
import math
import shutil
import subprocess
from pathlib import Path

import pytest

from sibi.core import kalimat_kamera as kk

ROOT = Path(__file__).resolve().parents[1]
W, H = 1280, 720


def tangan(cx, cy, terbuka=True, s=0.08):
    """21 landmark sintetis (koordinat gambar 0..1) dengan pergelangan di (cx, cy)."""
    p = [(cx, cy)]
    for jari in range(5):
        dx = (jari - 2) * 0.25 * s
        panjang = (1.0 if terbuka else 0.45) * s
        for ruas in range(1, 5):
            p.append((cx + dx * ruas / 4 * 1.6, cy - panjang * ruas / 4 * (1.2 if jari else 0.7)))
    return [[x, y, 0.0] for x, y in p]


def gerak(lintasan, n, terbuka=True):
    """Ubah fungsi lintasan t(0..1)->(x, y) menjadi n frame landmark."""
    return [tangan(*lintasan(i / (n - 1)), terbuka=terbuka) for i in range(n)]


def turun(t):
    return 0.5, 0.35 + 0.25 * t


def melingkar(t):
    return 0.5 + 0.08 * math.cos(2 * math.pi * t), 0.45 + 0.08 * math.sin(2 * math.pi * t)


def ke_samping(t):
    return 0.35 + 0.3 * t, 0.45


def pola(frames):
    return kk.rapikan(kk.urutan_ciri(frames, W, H))


def test_ciri_frame_ukuran_dan_cermin():
    c = kk.urutan_ciri([tangan(0.5, 0.5)], W, H)[0]
    assert len(c) == 42 and c[40] == c[41] == 0
    cc = kk.cerminkan(c)
    assert cc[0] == -c[0] and cc[1] == c[1]


def test_rapikan_buang_diam_di_awal_akhir():
    diam = [tangan(0.5, 0.35)] * 6
    seq = diam + gerak(turun, 10) + [tangan(0.5, 0.6)] * 6
    u = pola(seq)
    assert 10 <= len(u) <= 14
    assert u[0][40] == 0 and u[0][41] == 0


def test_rapikan_ambil_potongan_terpanjang():
    seq = gerak(turun, 4) + [None] + gerak(turun, 12)
    assert len(kk.rapikan(kk.urutan_ciri(seq, W, H))) >= 10


def test_dtw_cocok_meski_lebih_lambat_dan_tangan_kiri():
    t = pola(gerak(turun, 12))
    lambat = pola(gerak(turun, 20))
    beda = pola(gerak(ke_samping, 12))
    d_lambat = kk.jarak_akhir(t, lambat)
    assert d_lambat < kk.jarak_akhir(t, beda)
    assert d_lambat < 0.2
    kiri = kk.cerminkan_urutan(lambat)
    assert kk.jarak_akhir(kk.cerminkan_urutan(t), kiri) == pytest.approx(d_lambat, abs=1e-9)


def test_kalibrasi_lebih_kecil_dari_jarak_antar_pola():
    a, b = pola(gerak(turun, 12)), pola(gerak(melingkar, 16))
    amb = kk.kalibrasi([a, b])
    assert all(0 < x <= kk.AMBANG_MAKS for x in amb)
    assert amb[0] < kk.jarak_penuh(a, b)
    assert kk.kalibrasi([a]) == [kk.AMBANG_BAWAAN]


def _templat():
    a, b = pola(gerak(turun, 12)), pola(gerak(melingkar, 16))
    amb = kk.kalibrasi([a, b])
    return [
        {"kata": "TERIMA KASIH", "frames": a, "ambang": amb[0], "gerak": kk.total_gerak(a)},
        {"kata": "NAMA SAYA", "frames": b, "ambang": amb[1], "gerak": kk.total_gerak(b)},
    ]


def _jalankan(pengenal, frames):
    hasil = []
    for c in kk.urutan_ciri(frames, W, H):
        r = pengenal.update(c)
        if r:
            hasil.append(r[0])
    return hasil


def test_pengenal_mengenali_kalimat_yang_benar():
    p = kk.PengenalKalimat(_templat())
    diam = [tangan(0.5, 0.35)] * 5
    assert _jalankan(p, diam + gerak(turun, 15) + diam) == ["TERIMA KASIH"]
    p = kk.PengenalKalimat(_templat())
    assert _jalankan(p, diam + gerak(melingkar, 18) + diam) == ["NAMA SAYA"]


def test_pengenal_diam_atau_gerak_lain_tidak_dikenali():
    p = kk.PengenalKalimat(_templat())
    assert _jalankan(p, [tangan(0.5, 0.45)] * 40) == []
    assert _jalankan(p, gerak(ke_samping, 14, terbuka=False)) == []


def test_pengenal_tanpa_templat_tidak_berbuat_apa_apa():
    p = kk.PengenalKalimat([])
    assert _jalankan(p, gerak(turun, 15)) == []


@pytest.mark.skipif(shutil.which("node") is None, reason="node tidak terpasang")
def test_port_js_memberi_jarak_yang_sama(tmp_path):
    t = pola(gerak(turun, 12))
    q = pola(gerak(turun, 20)) + pola(gerak(ke_samping, 8))
    data = tmp_path / "data.json"
    data.write_text(json.dumps({"t": t, "q": q}))
    modul = (ROOT / "mobile" / "www" / "kalimat.js").as_uri()
    kode = (
        f"import {{ jarakAkhir, cerminkan }} from '{modul}';"
        "import fs from 'fs';"
        f"const d = JSON.parse(fs.readFileSync({json.dumps(str(data))}, 'utf8'));"
        "console.log(JSON.stringify([jarakAkhir(d.t, d.q), jarakAkhir(d.t.map(cerminkan), d.q)]));"
    )
    out = subprocess.run(["node", "--input-type=module", "-e", kode], capture_output=True, text=True, check=True)
    js = json.loads(out.stdout)
    assert js[0] == pytest.approx(kk.jarak_akhir(t, q), rel=1e-9)
    assert js[1] == pytest.approx(kk.jarak_akhir(kk.cerminkan_urutan(t), q), rel=1e-9)


def test_ciri_frame_js_sama_dengan_python(tmp_path):
    if shutil.which("node") is None:
        pytest.skip("node tidak terpasang")
    a, b = tangan(0.4, 0.5), tangan(0.45, 0.52)
    modul = (ROOT / "mobile" / "www" / "kalimat.js").as_uri()
    kode = (
        f"import {{ ciriFrame }} from '{modul}';"
        f"const a = {json.dumps(a)}, b = {json.dumps(b)};"
        f"const f1 = ciriFrame(a, {W}, {H}, null); const f2 = ciriFrame(b, {W}, {H}, f1.pergelangan);"
        "console.log(JSON.stringify([f1.ciri, f2.ciri]));"
    )
    out = subprocess.run(["node", "--input-type=module", "-e", kode], capture_output=True, text=True, check=True)
    js = json.loads(out.stdout)
    py = kk.urutan_ciri([a, b], W, H)
    for x, y in zip(js, py):
        assert x == pytest.approx(y, abs=1e-12)


def test_tangan_turun_dari_layar_langsung_memutuskan():
    p = kk.PengenalKalimat(_templat())
    hasil = _jalankan(p, gerak(turun, 15)) + [r[0] for r in [p.update(None)] if r]
    assert hasil == ["TERIMA KASIH"]


@pytest.mark.skipif(shutil.which("node") is None, reason="node tidak terpasang")
def test_pengenal_js_sama_dengan_python(tmp_path):
    templat = _templat()
    diam = [tangan(0.5, 0.35)] * 5
    urutan = diam + gerak(melingkar, 18) + diam + gerak(turun, 15) + diam + [tangan(0.5, 0.45)] * 20
    ciri = kk.urutan_ciri(urutan, W, H)
    py = kk.PengenalKalimat(templat)
    harap = [r[0] if r else None for r in (py.update(c) for c in ciri)]
    data = tmp_path / "d.json"
    data.write_text(json.dumps({"t": templat, "c": ciri}))
    modul = (ROOT / "mobile" / "www" / "kalimat.js").as_uri()
    kode = (
        f"import {{ PengenalKalimat }} from '{modul}';"
        "import fs from 'fs';"
        f"const d = JSON.parse(fs.readFileSync({json.dumps(str(data))}, 'utf8'));"
        "const p = new PengenalKalimat(d.t);"
        "console.log(JSON.stringify(d.c.map((c) => { const r = p.langkah(c); return r ? r[0] : null; })));"
    )
    out = subprocess.run(["node", "--input-type=module", "-e", kode], capture_output=True, text=True, check=True)
    assert json.loads(out.stdout) == harap
    assert [x for x in harap if x] == ["NAMA SAYA", "TERIMA KASIH"]
