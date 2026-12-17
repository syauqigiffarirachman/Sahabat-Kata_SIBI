"""Aturan kuis bertingkat (sibi/kuis.py; logika yang sama dipakai mobile/www/kuis.js)."""
import random

from sibi import content, kosakata, kuis


def test_jumlah_soal_terbatas_tanpa_kembar_dan_acak():
    for L in kuis.LEVEL:
        a = kuis.buat_soal(L["id"], rng=random.Random(1))
        b = kuis.buat_soal(L["id"], rng=random.Random(2))
        assert len(a) == L["soal"]
        assert len({q["benar"] for q in a}) == len(a)  # tidak ada soal kembar dalam satu sesi
        assert [q["benar"] for q in a] != [q["benar"] for q in b]  # beda tiap kali main


def test_semua_jenis_soal_muncul_bergiliran():
    jenis = {"huruf": {"huruf", "tangan", "awal"}, "kata": {"isyarat", "gambar", "baca"},
             "kalimat": {"lengkapi", "susun", "cocok"}}
    for lv, harap in jenis.items():
        assert {q["jenis"] for q in kuis.buat_soal(lv, rng=random.Random(3))} == harap


def test_opsi_kuis_kata_satu_kategori_dan_ada_di_kamus():
    kamus = {k for k, _g, _kat in kosakata.semua_kata()}
    for q in kuis.buat_soal("kata", rng=random.Random(4)):
        kat = {x[2] for x in q["pilihan"]}
        assert len(kat) == 1, q["pilihan"]
        assert all(x[0] in kamus for x in q["pilihan"])
        assert q["benar"] in [x[0] for x in q["pilihan"]]


def test_soal_kalimat_dari_kamus_dan_jawaban_ada_di_opsi():
    kalimat = {k for k, _g in content.KALIMAT}
    for seed in range(5):
        for q in kuis.buat_soal("kalimat", rng=random.Random(seed)):
            assert q["kalimat"] in kalimat
            if q["jenis"] in ("lengkapi", "cocok"):
                assert q["benar"] in q["pilihan"] and len(set(q["pilihan"])) == len(q["pilihan"])


def test_level_terbuka_bertahap():
    p = kuis.progres_kosong()
    L = kuis.LEVEL_ID
    assert kuis.terbuka(L["huruf"], p) and not kuis.terbuka(L["kata"], p)
    info = kuis.catat(p, "huruf", 80)
    assert [x["id"] for x in info["baru"]] == ["kata"]
    kuis.catat(p, "kata", 60)  # belum lulus
    assert not kuis.terbuka(L["seret"], p)
    info = kuis.catat(p, "kata", 90)
    assert [x["id"] for x in info["baru"]] == ["seret"] and info["berikut"]["id"] == "kalimat"
    kuis.catat(p, "kata", 70)
    info = kuis.catat(p, "kata", 100)
    assert [x["id"] for x in info["baru"]] == ["kalimat"]
    assert info["rekor"]


def test_penilaian_jawaban():
    q = {"jenis": "lengkapi", "benar": "tangan"}
    assert kuis.benar(q, "Tangan") and not kuis.benar(q, "jari")
    q = {"jenis": "susun", "benar": "Saya mau makan"}
    assert kuis.benar(q, "Saya mau makan") and not kuis.benar(q, "mau Saya makan")
    assert kuis.bintang(100) == 3 and kuis.bintang(70) == 2 and kuis.bintang(50) == 1 and kuis.bintang(10) == 0
