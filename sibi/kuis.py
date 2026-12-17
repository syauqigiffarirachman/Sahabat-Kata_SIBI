"""Aturan kuis bertingkat (sama dengan mobile/www/kuis.js), tanpa Streamlit agar bisa dites.

Masukan guru SLB:
- jumlah soal dibatasi per sesi dan diacak setiap kali main, tanpa soal kembar;
- semua soal dari kamus, opsi jawaban satu kategori agar tetap sesuai konteks;
- level: Huruf -> Kata -> Seret isyarat -> Kalimat, dibuka setelah lulus level sebelumnya.
"""
from __future__ import annotations

import random
import re

from sibi import content, kosakata

LULUS = 70

LEVEL = [
    {"id": "huruf", "judul": "Kuis Huruf", "ikon": "🔤", "soal": 10,
     "ket": "Tebak huruf, pilih tangan, dan huruf awal benda.", "syarat": None},
    {"id": "kata", "judul": "Kuis Kata", "ikon": "🖼️", "soal": 15,
     "ket": "Cocokkan isyarat, gambar, dan tulisan kata.", "syarat": ("huruf", 1)},
    {"id": "seret", "judul": "Susun Isyarat", "ikon": "✋", "soal": 8,
     "ket": "Pilih gambar tangan SIBI sesuai gambar.", "syarat": ("kata", 1)},
    {"id": "kalimat", "judul": "Kuis Kalimat", "ikon": "💬", "soal": 10,
     "ket": "Lengkapi, susun, dan cocokkan kalimat dengan gambar.", "syarat": ("kata", 3)},
]
LEVEL_ID = {L["id"]: L for L in LEVEL}


def bintang(skor: int) -> int:
    return 3 if skor >= 90 else 2 if skor >= LULUS else 1 if skor >= 50 else 0


def progres_kosong() -> dict:
    return {L["id"]: {"main": 0, "lulus": 0, "terbaik": 0} for L in LEVEL}


def terbuka(L: dict, progres: dict) -> bool:
    if not L["syarat"]:
        return True
    lv, kali = L["syarat"]
    return progres[lv]["lulus"] >= kali


def catat(progres: dict, level_id: str, skor: int) -> dict:
    """Simpan hasil satu sesi. Mengembalikan info: level baru terbuka, rekor, kemajuan."""
    sebelum = {L["id"] for L in LEVEL if terbuka(L, progres)}
    pr = progres[level_id]
    rekor = pr["main"] > 0 and skor > pr["terbaik"]
    pr["main"] += 1
    if skor >= LULUS:
        pr["lulus"] += 1
    pr["terbaik"] = max(pr["terbaik"], skor)
    baru = [L for L in LEVEL if terbuka(L, progres) and L["id"] not in sebelum]
    berikut = next((L for L in LEVEL if L["syarat"] and L["syarat"][0] == level_id
                    and not terbuka(L, progres)), None)
    return {"baru": baru, "rekor": rekor, "berikut": berikut, "lulus": pr["lulus"]}


# ---------------------------------------------------------------- bank soal
def _pecah(kalimat: str) -> list[str]:
    return [t for t in re.sub(r"[.,?!]", "", kalimat).split() if t]


def _bank_kata() -> list[tuple]:
    """Kata bergambar konkret (bukan kata bantu/sapaan), satu kata, 3-8 huruf."""
    return [(k, g, kat) for k, g, kat in kosakata.semua_kata()
            if kat not in (content.KATA_BANTU, "Sapaan") and re.fullmatch(r"[A-Za-z]{3,8}", k)]


def _sekategori(item, bank, n, rng):
    k, _g, kat = item
    sama = [x for x in bank if x[2] == kat and x[0] != k]
    rng.shuffle(sama)
    if len(sama) < n:
        lain = [x for x in bank if x[2] != kat and x[0] != k]
        rng.shuffle(lain)
        sama += lain
    return sama[:n]


def _giliran(jenis, n, rng):
    out = []
    while len(out) < n:
        j = list(jenis)
        rng.shuffle(j)
        out += j
    return out[:n]


def _acak(xs, rng):
    xs = list(xs)
    rng.shuffle(xs)
    return xs


def buat_soal(level_id: str, n: int | None = None, rng: random.Random | None = None) -> list[dict]:
    rng = rng or random.Random()
    n = n or LEVEL_ID[level_id]["soal"]
    huruf = [h for h in content.HURUF]

    if level_id == "huruf":
        urut = _giliran(["huruf", "tangan", "awal"], n, rng)
        out = []
        for h, j in zip(_acak(huruf, rng)[:n], urut):
            pilihan = _acak([h] + _acak([x for x in huruf if x != h], rng)[:3], rng)
            contoh = (content.CONTOH_KATA.get(h) or [None])[0]
            if j == "awal" and not contoh:
                j = "huruf"
            out.append({"jenis": j, "benar": h, "pilihan": pilihan, "contoh": contoh})
        return out

    if level_id == "kata":
        bank = _bank_kata()
        urut = _giliran(["isyarat", "gambar", "baca"], n, rng)
        return [{"jenis": j, "item": item, "benar": item[0],
                 "pilihan": _acak([item] + _sekategori(item, bank, 3, rng), rng)}
                for item, j in zip(_acak(bank, rng)[:n], urut)]

    if level_id == "seret":
        bank = [x for x in _bank_kata() if len(x[0]) <= 5]
        out = []
        for item in _acak(bank, rng)[:n]:
            hs = list(item[0].upper())
            pengecoh = _acak([x for x in huruf if x not in hs], rng)[:2]
            out.append({"jenis": "seret", "item": item, "benar": item[0], "huruf": hs,
                        "kepingan": _acak(list(enumerate(hs + pengecoh)), rng), "isi": []})
        return out

    # kalimat
    kamus = {kosakata.kunci(k): (k, g, kat) for k, g, kat in kosakata.semua_kata()}
    bank = [x for x in kosakata.semua_kata() if re.fullmatch(r"[A-Za-z]{2,8}", x[0])]
    urut = _giliran(["lengkapi", "susun", "cocok"], n, rng)
    out = []
    for (kalimat, g), j in zip(_acak(content.KALIMAT, rng)[:n], urut):
        kata = _pecah(kalimat)
        if j == "lengkapi":
            calon = [i for i, t in enumerate(kata)
                     if kosakata.kunci(t) in kamus and kamus[kosakata.kunci(t)][2] != content.KATA_BANTU]
            i = rng.choice(calon) if calon else len(kata) - 1
            item = kamus.get(kosakata.kunci(kata[i]), (kata[i], "", ""))
            kecil = kata[i] == kata[i].lower()
            pakai = {kosakata.kunci(t) for t in kata}
            lain = [x[0].lower() if kecil else x[0]
                    for x in _sekategori(item, [x for x in bank if kosakata.kunci(x[0]) not in pakai], 3, rng)]
            out.append({"jenis": "lengkapi", "kalimat": kalimat, "g": g, "kata": kata, "i": i,
                        "benar": kata[i], "pilihan": _acak([kata[i]] + lain, rng)})
        elif j == "cocok":
            lain = [x for x in content.KALIMAT if x[0] != kalimat and x[1] != g]
            mirip = _acak([x for x in lain if _pecah(x[0])[0] == kata[0]], rng)
            sisa = _acak([x for x in lain if x not in mirip], rng)
            pengecoh = [x[0] for x in (mirip + sisa)[:2]]
            out.append({"jenis": "cocok", "kalimat": kalimat, "g": g, "kata": kata,
                        "benar": kalimat, "pilihan": _acak([kalimat] + pengecoh, rng)})
        else:
            urutan = list(range(len(kata)))
            ac = _acak(urutan, rng)
            while len(kata) > 1 and ac == urutan:
                ac = _acak(urutan, rng)
            out.append({"jenis": "susun", "kalimat": kalimat, "g": g, "kata": kata, "acak": ac,
                        "susun": [], "benar": " ".join(kata)})
    return out


def benar(q: dict, jawab: str) -> bool:
    if q["jenis"] == "susun":
        return jawab == q["benar"]
    return (kosakata.kunci(jawab) == kosakata.kunci(q["benar"])
            and len(jawab.split()) == len(q["benar"].split()))
