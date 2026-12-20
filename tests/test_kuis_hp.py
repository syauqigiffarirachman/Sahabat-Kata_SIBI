"""Kuis aplikasi HP (mobile/www/kuis_soal.js): ribuan sesi acak diperiksa agar setiap soal
valid (jawaban ada & tunggal, foto ada, pilihan tidak bentrok) dan cukup menantang
(pengecoh mirip dengan jawabannya)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from sibi import content

ROOT = Path(__file__).resolve().parents[1]
NODE = shutil.which("node")


def data():
    return {
        "huruf": list(content.HURUF),
        "kamus": [[kat, [list(x) for x in daftar]] for kat, daftar in content.KAMUS.items()],
        "kataLain": [k for v in content.CONTOH_KATA.values() for k, _g in v],
        "kalimat": [list(x) for x in content.KUIS_KALIMAT],
    }


def test_foto_kuis_ada():
    for h in content.HURUF:
        assert (ROOT / "static" / "hands" / "foto" / f"{h}.webp").exists(), h
    for _kat, daftar in content.KAMUS.items():
        for _k, f in daftar:
            assert (ROOT / "static" / "foto_kamus" / f"{f}.webp").exists(), f


def test_kalimat_kuis_cocok_dengan_foto():
    foto = {f: k.lower() for d in content.KAMUS.values() for k, f in d}
    kal = [k for k, _f, _kk in content.KUIS_KALIMAT]
    assert len(set(kal)) == len(kal)
    for k, f, kunci in content.KUIS_KALIMAT:
        assert f in foto, f
        assert foto[f] == kunci  # kata kunci = nama foto, jadi gambar & kalimat pasti nyambung
        assert kunci in k.lower().replace(".", "").split()


SKRIP = r"""
import * as S from "./mobile/www/kuis_soal.js";
const D0 = JSON.parse(process.argv[2]);
const D = S.siapkanData(D0);
let seed = 7; const rng = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
const masalah = []; const catat = (m, q) => { if (masalah.length < 30) masalah.push(m + " :: " + JSON.stringify(q)); };
const fotoAda = new Set(D.foto.map((x) => x.foto));
const kataFoto = new Map(D.foto.map((x) => [x.kata.toLowerCase(), x.foto]));
const mirip = (a, b) => S.MIRIP_TANGAN.some((g) => g.includes(a) && g.includes(b));
const stat = { awalSama: 0, kataOpsi: 0, tanganMirip: 0, tanganOpsi: 0 };
const katKata = new Map(D.foto.map((x) => [x.kata.toLowerCase(), x.kat]));
const katKalimat = new Map(D.kalimat.map((x) => [x[0], D.kat.get(x[1])]));
for (const L of S.LEVEL) {
  for (let s = 0; s < 1500; s++) {
    const soal = S.buatSoal(L.id, L.soal, D, rng);
    if (soal.length !== L.soal) catat("jumlah soal", { L: L.id, n: soal.length });
    const kunci = soal.map((q) => q.jenis === "awal" || q.jenis === "tangan" || q.jenis === "pilihTangan" ? q.benar : (q.kalimat || q.kata));
    if (new Set(kunci).size !== kunci.length) catat("soal kembar", kunci);
    for (const q of soal) {
      if (!L.jenis.includes(q.jenis)) catat("jenis asing", q);
      if (q.foto && !fotoAda.has(q.foto)) catat("foto tidak ada", q);
      if (q.pilihan) {
        const nilai = q.pilihan.map((p) => (Array.isArray(p) ? p[0] : p));
        const harus = q.jenis === "cocok" ? 3 : 4;
        if (nilai.length !== harus) catat("jumlah pilihan", q);
        if (new Set(nilai.map((x) => x.toLowerCase())).size !== nilai.length) catat("pilihan kembar", q);
        if (nilai.filter((x) => x === q.benar).length !== 1) catat("jawaban tidak tunggal", q);
        // pilihan tidak boleh sama-sama bisa benar
        const nama = q.jenis === "cocok" ? q.pilihan.map((k) => D.kalimat.find((x) => x[0] === k)[2]) : nilai.map((x) => x.toLowerCase());
        for (let i = 0; i < nama.length; i++) for (let j = i + 1; j < nama.length; j++)
          if (S.bentrok(nama[i], nama[j])) catat("pilihan bentrok", q);
        // semua pilihan satu kategori dengan jawabannya (soal hewan -> semua hewan)
        const katP = q.jenis === "cocok" ? nilai.map((k) => katKalimat.get(k)) : q.jenis === "awal" ? [] : nilai.map((k) => katKata.get(k.toLowerCase()));
        const katQ = q.kat || katKata.get(String(q.kata).toLowerCase());
        if (katP.some((k) => k !== katQ)) catat("pilihan beda kategori", q);
        if (Array.isArray(q.pilihan[0])) for (const [k, f] of q.pilihan) if (kataFoto.get(k.toLowerCase()) !== f) catat("foto salah pasang", q);
      }
      if (["tangan", "pilihTangan"].includes(q.jenis)) {
        stat.tanganOpsi += 3;
        stat.tanganMirip += q.pilihan.filter((h) => h !== q.benar && mirip(h, q.benar)).length;
        if (!q.pilihan.some((h) => h !== q.benar && mirip(h, q.benar))) catat("pengecoh tangan tidak mirip", q);
      }
      if (q.jenis === "awal") {
        if (q.kata[0].toUpperCase() !== q.benar) catat("huruf awal salah", q);
        if (kataFoto.get(q.kata.toLowerCase()) !== q.foto) catat("foto awal salah", q);
      }
      if (["fotoKata", "lengkapi"].includes(q.jenis)) {
        const lain = q.pilihan.filter((k) => k !== q.benar);
        stat.kataOpsi += lain.length;
        stat.awalSama += lain.filter((k) => k[0].toLowerCase() === q.benar[0].toLowerCase()).length;
      }
      if (["fotoKata", "kataFoto", "isyaratFoto"].includes(q.jenis) && kataFoto.get(q.benar.toLowerCase()) !== q.foto) catat("kata-foto salah", q);
      if (q.jenis === "seret") {
        if (q.huruf.join("") !== q.benar || q.benar !== q.kata.toUpperCase()) catat("seret huruf", q);
        const keping = q.kepingan.map((k) => k.h);
        const sisa = [...keping]; for (const h of q.huruf) { const i = sisa.indexOf(h); if (i < 0) catat("keping kurang", q); else sisa.splice(i, 1); }
        if (sisa.length !== 2 || sisa.some((h) => q.huruf.includes(h))) catat("pengecoh seret", q);
      }
      if (q.jenis === "lengkapi" && q.kata[q.j] !== q.benar) catat("lengkapi", q);
      if (q.jenis === "susun") {
        if (katKata.get(q.keping.at(-1)) !== q.kat) catat("keping susun beda kategori", q);
        if (q.keping.length !== q.kata.length + 1 || q.kata.includes(q.keping.at(-1))) catat("susun keping", q);
        if ([...q.acak].sort((a, b) => a - b).join() !== q.keping.map((_, i) => i).join()) catat("susun acak", q);
        if (q.benar !== q.kata.join(" ")) catat("susun benar", q);
      }
      if (q.kalimat) { const k = D.kalimat.find((x) => x[0] === q.kalimat); if (!k || k[1] !== q.foto) catat("kalimat-foto", q); }
    }
  }
}
console.log(JSON.stringify({ masalah, stat }));
"""


@pytest.mark.skipif(NODE is None, reason="node tidak terpasang")
def test_ribuan_sesi_kuis_valid_dan_menantang(tmp_path):
    skrip = ROOT / "_uji_kuis_tmp.mjs"
    skrip.write_text(SKRIP, encoding="utf-8")
    try:
        out = subprocess.run([NODE, str(skrip), json.dumps(data())], cwd=ROOT, capture_output=True,
                             text=True, encoding="utf-8", timeout=120)
    finally:
        skrip.unlink()
    assert out.returncode == 0, out.stderr
    hasil = json.loads(out.stdout)
    assert hasil["masalah"] == []
    st = hasil["stat"]
    # pengecoh kata kini wajib SEKATEGORI (permintaan guru), jadi yang berhuruf awal sama lebih jarang;
    # mayoritas pengecoh tangan tetap berbentuk mirip
    assert st["awalSama"] / st["kataOpsi"] > 0.15, st
    assert st["tanganMirip"] / st["tanganOpsi"] > 0.6, st
