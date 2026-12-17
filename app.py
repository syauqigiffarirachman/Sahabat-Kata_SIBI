"""Sahabat Kata: kamus dan media belajar huruf & contoh kata untuk anak Tuli.

Halaman utama (cepat, tanpa kamera / model AI):
1. Belajar huruf : gambar tangan realistis A-Z, cara membentuk, tips, contoh kata
2. Kamus kata    : 300+ kosakata anak per kategori, isyarat kata, kalimat
3. Kuis          : tebak huruf, kata, dan kalimat dari isyarat
4. Eja kata      : ketik kata, lihat deretan isyarat hurufnya
5. Kamera & suara: fitur lanjutan (dimuat hanya saat dibuka)
"""

import html
import random
import time

import streamlit as st

from sibi import content, kosakata, kuis, mulut, suara, ui

st.set_page_config(
    page_title="Sahabat Kata",
    page_icon=":material/sign_language:",
    layout="wide",
)

ui.ensure_hand_files()
HURUF = list(content.HURUF)
HALAMAN = {
    "belajar": ":material/menu_book: Belajar huruf",
    "kamus": ":material/search: Kamus kata",
    "kuis": ":material/quiz: Kuis",
    "eja": ":material/spellcheck: Eja kata",
    "kamera": ":material/photo_camera: Kamera & suara",
}


TAMPILAN = {
    "web": ":material/computer: Web",
    "apk": ":material/smartphone: Aplikasi HP",
}
# Navigasi bawah (APK): (kunci, ikon, label pendek)
NAV_APK = [
    ("belajar", ":material/menu_book:", "Belajar"),
    ("kamus", ":material/search:", "Kamus"),
    ("kuis", ":material/quiz:", "Kuis"),
    ("eja", ":material/spellcheck:", "Eja"),
    ("kamera", ":material/photo_camera:", "Kamera"),
]


def _hp_dari_user_agent() -> bool:
    try:
        ua = st.context.headers.get("User-Agent", "")
    except Exception:
        return False
    return any(k in ua for k in ("Android", "iPhone", "iPod", "Mobile"))


def apk() -> bool:
    return st.session_state.tampilan == "apk"


def ganti_tampilan():
    st.session_state.tampilan = st.session_state.pilih_tampilan
    st.query_params["tampilan"] = st.session_state.tampilan


def buka(kunci: str):
    st.session_state.halaman = kunci


def init_state():
    ss = st.session_state
    if "tampilan" not in ss:
        # ?tampilan=apk / ?tampilan=web memaksa; selain itu ikuti perangkat.
        q = st.query_params.get("tampilan")
        ss.tampilan = q if q in TAMPILAN else ("apk" if _hp_dari_user_agent() else "web")
    ss.setdefault("pilih_tampilan", ss.tampilan)
    ss.setdefault("halaman", "belajar")
    ss.setdefault("huruf", "A")
    ss.setdefault("bisa", set())
    ss.setdefault("kuis_sesi", None)


def pilih(h: str):
    st.session_state.huruf = h


def geser(delta: int):
    i = HURUF.index(st.session_state.huruf)
    st.session_state.huruf = HURUF[(i + delta) % len(HURUF)]


def tandai_bisa():
    st.session_state.bisa.symmetric_difference_update({st.session_state.huruf})


def bicara(teks: str):
    """Minta suara diputar; pemutar dipasang di akhir halaman (lihat main)."""
    st.session_state.putar = {"teks": teks, "id": f"{teks}|{time.time()}"}


# ---------------------------------------------------------------- halaman
def halaman_belajar():
    bisa = st.session_state.bisa
    with st.container(horizontal=True, gap="small", key="chiprow",
                      horizontal_alignment="left" if apk() else "center"):
        for h in HURUF:
            st.button(
                h, key=f"pick_{h}", on_click=pilih, args=(h,),
                type="primary" if h == st.session_state.huruf else "secondary",
                icon=":material/star:" if h in bisa else None,
            )

    st.progress(len(bisa) / len(HURUF), text=f"{len(bisa)} dari {len(HURUF)} huruf sudah bisa")

    h = st.session_state.huruf
    info = content.HURUF[h]
    if apk():  # satu kolom: gambar, lalu penjelasan
        kiri, kanan = st.container(), st.container()
    else:
        kiri, kanan = st.columns([1.15, 1.5], gap="large", vertical_alignment="center")
    with kiri:
        st.html(ui.hand_svg(h, 300 if apk() else 380))
    with kanan:
        huruf_html = (f'<div class="sb-bigletter">{h}</div>'
                      f'<div class="sb-ucap">dibaca “{content.BUNYI[h]["ucap"]}”</div>')
        if apk():  # layar sempit: huruf di atas, wajah selebar layar
            st.html(huruf_html)
            mulut.mulut_huruf(h, key="mulut_belajar", size=280)
        else:
            huruf_col, mulut_col = st.columns([1, 1.5], vertical_alignment="center")
            huruf_col.html(huruf_html)
            with mulut_col:
                mulut.mulut_huruf(h, key="mulut_belajar", size=260)
        st.html(f'<div class="sb-desc">{info["deskripsi"]}</div>'
                f'<div class="sb-tip">💡 {info["tips"]}</div>'
                f'<div class="sb-mouth">👄 <b>Gerak mulut:</b> {content.BUNYI[h]["mulut"]}</div>')
        if h in ("J", "Z"):
            st.info("Huruf ini bergerak. Gambar menunjukkan posisi awal tangan.", icon=":material/info:")
        b1, b2, b3 = st.columns(3)
        b1.button("Kembali" if apk() else "Sebelumnya", on_click=geser, args=(-1,),
                  icon=":material/arrow_back:", width="stretch")
        b2.button(
            ("Bisa!" if apk() else "Sudah bisa!") if h in bisa else ("Bisa" if apk() else "Sudah bisa"),
            on_click=tandai_bisa,
            icon=":material/star:", type="primary" if h in bisa else "secondary", width="stretch",
        )
        b3.button("Lanjut" if apk() else "Berikutnya", on_click=geser, args=(1,),
                  icon=":material/arrow_forward:", width="stretch")

    st.subheader(f"Kata yang diawali huruf {h}")
    contoh = content.CONTOH_KATA.get(h, [])
    cols = [st.container() for _ in contoh] if apk() else st.columns(max(len(contoh), 2), gap="medium")
    for col, (kata, emoji) in zip(cols, contoh):
        with col:
            st.html(ui.word_card(kata, emoji))
            st.button(f"Dengarkan “{kata}”", key=f"say_{kata}", on_click=bicara, args=(kata,),
                      icon=":material/volume_up:", width="stretch")


def halaman_kamus():
    bagian = st.segmented_control(
        "Bagian kamus", ["kata", "isyarat", "kalimat"], default="kata", required=True,
        format_func={"kata": "🖼️ Kata bergambar", "isyarat": "👋 Isyarat kata", "kalimat": "💬 Kalimat"}.get,
        label_visibility="collapsed", key="kamus_bagian",
    )
    q = st.text_input("Cari", placeholder="Contoh: makan, kucing, merah",
                      icon=":material/search:", key="kamus_cari").strip().lower()

    if bagian == "kata":
        kat_list = kosakata.kategori()
        pilih_kat = st.pills(
            "Kategori", ["Semua"] + [k for k, _i, _n in kat_list], default="Semua",
            format_func=lambda k: "🌈 Semua" if k == "Semua" else next(f"{i} {k} ({n})" for kk, i, n in kat_list if kk == k),
            label_visibility="collapsed", key="kamus_kat",
        ) or "Semua"
        hasil = [(k, e) for k, e, kat in kosakata.semua_kata()
                 if (pilih_kat == "Semua" or kat == pilih_kat) and (not q or q in k.lower())]
        if not hasil:
            st.info("Kata tidak ditemukan. Coba kategori “Semua” atau kata lain.", icon=":material/search_off:")
            return
        st.caption(f"{len(hasil)} kata bergambar")
        st.html(ui.word_grid(hasil, 44 if apk() else 52))

    elif bagian == "isyarat":
        kata_isyarat = {
            k: v for k, v in content.KATA_ISYARAT.items()
            if not q or q in k.lower() or q in v["deskripsi"].lower()
        }
        if not kata_isyarat:
            st.info("Isyarat kata tidak ditemukan.", icon=":material/search_off:")
            return
        st.caption(f"{len(kata_isyarat)} isyarat kata sehari-hari. "
                   "Kata bertanda 📷 juga bisa dikenali kamera (mode Isyarat kata).")
        for kata, v in kata_isyarat.items():
            kam = content.KATA_KAMERA.get(kata)
            with st.expander(kata.title() + (" 📷" if kam else ""), icon=":material/waving_hand:"):
                st.html(f'<div class="sb-desc">{v["deskripsi"]}</div><div class="sb-tip">💡 {v["tips"]}</div>')
                if kam:
                    st.caption(f"📷 Di kamera: {kam['cara']}")
                st.button("Dengarkan", key=f"dengar_is_{kata}", on_click=bicara, args=(kata.capitalize(),),
                          icon=":material/volume_up:")

    else:
        kal = [(k, e) for k, e in content.KALIMAT if not q or q in k.lower()]
        if not kal:
            st.info("Kalimat tidak ditemukan.", icon=":material/search_off:")
            return
        st.caption(f"{len(kal)} kalimat sehari-hari. Buka untuk melihat isyarat tiap katanya.")
        for kalimat, emoji in kal:
            with st.expander(f"{ui.teks_gambar(emoji)} {kalimat}".strip()):
                for t in kalimat.rstrip(".?!").replace(",", "").split():
                    st.html(f'<b style="font-size:20px">{t}</b>{ui.spelling_strip(t, 52)}')
                st.button("Dengarkan", key=f"dengar_kal_{kalimat}", on_click=bicara, args=(kalimat,),
                          icon=":material/volume_up:")


# ---------------------------------------------------------------- kuis (aturan di sibi/kuis.py)
def _sesi():
    return st.session_state.get("kuis_sesi")


def mulai_kuis(level_id: str, soal=None, latihan: bool = False):
    st.session_state.kuis_sesi = {
        "level": level_id, "soal": soal or kuis.buat_soal(level_id), "no": 0, "benar": 0,
        "jawab": None, "ok": None, "riwayat": [], "beruntun": 0, "maks": 0,
        "latihan": latihan, "hasil": None,
    }


def ke_menu_kuis():
    st.session_state.kuis_sesi = None


def latih_salah():
    s = _sesi()
    salah = [dict(q, susun=[], isi=[]) for q, ok in s["riwayat"] if not ok]
    random.shuffle(salah)
    mulai_kuis(s["level"], salah, latihan=True)


def jawab_kuis(nilai: str):
    s = _sesi()
    if s["jawab"] is not None:
        return
    q = s["soal"][s["no"]]
    s["jawab"] = nilai
    s["ok"] = kuis.benar(q, nilai)
    s["riwayat"].append((q, s["ok"]))
    if s["ok"]:
        s["benar"] += 1
        s["beruntun"] += 1
        s["maks"] = max(s["maks"], s["beruntun"])
    else:
        s["beruntun"] = 0
    if q["jenis"] == "awal":
        bicara(q["contoh"][0])
    elif q["jenis"] in ("huruf", "tangan"):
        bicara(q["benar"])
    else:
        bicara(q.get("kalimat") or q["benar"])


def lanjut_kuis():
    s = _sesi()
    if s["no"] + 1 < len(s["soal"]):
        s["no"] += 1
        s["jawab"] = None
        s["ok"] = None
        return
    skor = round(s["benar"] / len(s["soal"]) * 100)
    info = {"skor": skor, "baru": [], "rekor": False, "berikut": None, "lulus": 0}
    if not s["latihan"]:
        info.update(kuis.catat(st.session_state.kuis_progres, s["level"], skor))
    s["hasil"] = info


def pilih_susun(i: int):
    s = _sesi()
    q = s["soal"][s["no"]]
    if s["jawab"] is None and i not in q["susun"]:
        q["susun"].append(i)
        if len(q["susun"]) == len(q["kata"]):
            jawab_kuis(" ".join(q["kata"][j] for j in q["susun"]))


def ulang_susun():
    s = _sesi()
    s["soal"][s["no"]]["susun"] = []


def pasang_keping(i: int):
    s = _sesi()
    q = s["soal"][s["no"]]
    if s["jawab"] is None and i not in [k for k, _h in q["isi"]]:
        q["isi"].append(next(k for k in q["kepingan"] if k[0] == i))
        if len(q["isi"]) == len(q["huruf"]):
            jawab_kuis("".join(h for _k, h in q["isi"]))


def kosongkan_keping():
    s = _sesi()
    s["soal"][s["no"]]["isi"] = []


def _tombol_opsi(q, items, kolom: int = 2):
    """items: [(label, nilai, html_di_atas_tombol_atau_None)]."""
    s = _sesi()
    for i in range(0, len(items), kolom):
        for col, (label, nilai, atas) in zip(st.columns(kolom), items[i:i + kolom]):
            with col:
                if atas:
                    st.html(f'<div style="text-align:center">{atas}</div>')
                tanda = ""
                if s["jawab"] is not None and nilai == q["benar"]:
                    tanda = "✅ "
                elif s["jawab"] is not None and nilai == s["jawab"]:
                    tanda = "❌ "
                st.button(tanda + label, key=f"opsi_{s['no']}_{i}_{nilai}", on_click=jawab_kuis, args=(nilai,),
                          width="stretch", disabled=s["jawab"] is not None,
                          type="primary" if s["jawab"] is not None and nilai == q["benar"] else "secondary")


def _soal(q):
    s = _sesi()
    j = q["jenis"]
    besar = 220 if apk() else 280
    if j == "huruf":
        st.subheader("Huruf apa ini?")
        st.html(f'<div style="display:flex;justify-content:center">{ui.hand_svg(q["benar"], besar)}</div>')
        _tombol_opsi(q, [(h, h, None) for h in q["pilihan"]], 4 if not apk() else 2)
    elif j == "tangan":
        st.subheader("Mana isyarat tangan huruf ini?")
        st.html(f'<div class="sb-soal" style="font-size:96px;color:#4C6FFF">{q["benar"]}</div>')
        _tombol_opsi(q, [(f"Pilih {'ABCD'[i]}", h, ui.hand_tile(h, 110, label=False))
                         for i, h in enumerate(q["pilihan"])], 4 if not apk() else 2)
    elif j == "awal":
        st.subheader("Benda ini diawali huruf apa?")
        kata, g = q["contoh"]
        st.html(f'<div class="sb-soal">{ui.gambar(g, 150) if g.startswith("img:") else f"<span style=font-size:120px>{g}</span>"}</div>')
        if s["jawab"] is not None:
            st.html(f'<div class="sb-soal" style="font-size:40px">{_kata_bulat(kata, q["benar"])}</div>')
        _tombol_opsi(q, [(h, h, None) for h in q["pilihan"]], 4 if not apk() else 2)
    elif j == "isyarat":
        st.subheader("Kata apa ini? Baca isyarat hurufnya.")
        st.html(ui.spelling_strip(q["benar"], 70 if apk() else 90, label=False))
        _tombol_opsi(q, [(f"{ui.teks_gambar(g)} {k}".strip(), k, ui.gambar(g, 64) if g.startswith("img:") else None)
                         for k, g, _kat in q["pilihan"]])
    elif j == "gambar":
        st.subheader("Isyarat mana yang sesuai gambar ini?")
        g = q["item"][1]
        st.html(f'<div class="sb-soal">{ui.gambar(g, 150) if g.startswith("img:") else f"<span style=font-size:110px>{g}</span>"}</div>')
        _tombol_opsi(q, [(f"Pilih {'ABCD'[i]}", k, ui.spelling_strip(k, 40, label=False))
                         for i, (k, _g, _kat) in enumerate(q["pilihan"])], 1)
    elif j == "baca":
        st.subheader("Gambar mana yang sesuai kata ini?")
        st.html(f'<div class="sb-soal" style="font-size:48px;letter-spacing:.06em">{html.escape(q["benar"].upper())}</div>')
        _tombol_opsi(q, [(ui.teks_gambar(g) or f"Pilih {'ABCD'[i]}", k, ui.gambar(g, 96) if g.startswith("img:") else None)
                         for i, (k, g, _kat) in enumerate(q["pilihan"])])
    elif j == "seret":
        st.subheader("Pilih gambar tangan SIBI sesuai gambar ini, huruf demi huruf!")
        g = q["item"][1]
        st.html(f'<div class="sb-soal">{ui.gambar(g, 140) if g.startswith("img:") else f"<span style=font-size:110px>{g}</span>"}</div>')
        kotak = "".join(ui.hand_tile(h, 70, label=False) for _k, h in q["isi"])
        kotak += "".join('<div style="width:70px;height:70px;border:3px dashed #AEB8E0;border-radius:16px"></div>'
                         for _ in range(len(q["huruf"]) - len(q["isi"])))
        st.html(f'<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">{kotak}</div>')
        dipakai = {k for k, _h in q["isi"]}
        cols = st.columns(min(len(q["kepingan"]), 4 if apk() else 7))
        for n, (k, h) in enumerate(q["kepingan"]):
            with cols[n % len(cols)]:
                st.html(ui.hand_tile(h, 70, label=False))
                st.button("Pasang", key=f"keping_{s['no']}_{k}", on_click=pasang_keping, args=(k,),
                          disabled=s["jawab"] is not None or k in dipakai, width="stretch")
        if q["isi"] and s["jawab"] is None:
            st.button("Kosongkan", on_click=kosongkan_keping, icon=":material/undo:")
    elif j == "lengkapi":
        st.subheader("Lengkapi kalimatnya!")
        kata = [("<u>?</u>" if i == q["i"] and s["jawab"] is None else html.escape(t)) for i, t in enumerate(q["kata"])]
        st.html(f'<div class="sb-soal">{ui.gambar(q["g"], 56)} {" ".join(kata)}</div>'
                f'<p style="text-align:center;font-weight:700;color:#6B7499">Isyarat kata yang hilang:</p>'
                f'{ui.spelling_strip(q["benar"], 64 if apk() else 84, label=False)}')
        _tombol_opsi(q, [(k, k, None) for k in q["pilihan"]])
    elif j == "cocok":
        st.subheader("Kalimat mana yang sesuai gambar ini?")
        g = q["g"]
        st.html(f'<div class="sb-soal">{ui.gambar(g, 150) if g.startswith("img:") else f"<span style=font-size:110px>{g}</span>"}</div>')
        _tombol_opsi(q, [(k, k, None) for k in q["pilihan"]], 1)
    else:
        st.subheader("Susun kalimatnya! Baca isyarat tiap kata, lalu tekan kata sesuai urutan.")
        st.html(f'<div class="sb-soal">{ui.gambar(q["g"], 96)}</div>'
                + "".join(ui.spelling_strip(t, 40 if apk() else 52, label=False) for t in q["kata"]))
        tersusun = " ".join(q["kata"][i] for i in q["susun"])
        st.html(f'<div class="sb-susun">{html.escape(tersusun) or "…"}</div>')
        with st.container(horizontal=True, gap="small"):
            for i in q["acak"]:
                st.button(q["kata"][i], key=f"susun_{s['no']}_{i}", on_click=pilih_susun, args=(i,),
                          disabled=s["jawab"] is not None or i in q["susun"])
        if q["susun"] and s["jawab"] is None:
            st.button("Ulangi susunan", on_click=ulang_susun, icon=":material/undo:")


def _jawaban_teks(q) -> str:
    if q["jenis"] == "awal":
        return f"huruf {q['benar']} ({q['contoh'][0]})"
    if q["jenis"] in ("huruf", "tangan"):
        return f"huruf {q['benar']}"
    if q.get("item"):
        return f"{ui.teks_gambar(q['item'][1])} {q['benar']}".strip()
    return f"“{q['kalimat']}”"


def _layar_soal():
    s = _sesi()
    L = kuis.LEVEL_ID[s["level"]]
    q = s["soal"][s["no"]]
    with st.container(horizontal=True, vertical_alignment="center"):
        st.button("", icon=":material/close:", on_click=ke_menu_kuis, help="Keluar (sesi ini tidak dihitung)")
        st.markdown(f"**{L['ikon']} {L['judul']}{' · latihan' if s['latihan'] else ''}**  \n"
                    f"Soal {s['no'] + 1} / {len(s['soal'])} · Benar {s['benar']}")
    st.progress(s["no"] / len(s["soal"]))
    _soal(q)
    if s["jawab"] is not None:
        if s["ok"]:
            st.success(f"Hebat! Jawabannya {_jawaban_teks(q)} 🎉", icon=":material/celebration:")
            if s["beruntun"] >= 3:
                st.markdown(f"### 🔥 {s['beruntun']} benar beruntun!")
        else:
            st.error(f"Belum tepat. Jawabannya {_jawaban_teks(q)}", icon=":material/refresh:")
        terakhir = s["no"] + 1 == len(s["soal"])
        st.button("Lihat skor 🏁" if terakhir else "Soal berikutnya", on_click=lanjut_kuis, type="primary",
                  icon=None if terakhir else ":material/arrow_forward:", width="stretch", key=f"lanjut_{s['no']}")


def _layar_hasil():
    s = _sesi()
    L = kuis.LEVEL_ID[s["level"]]
    h = s["hasil"]
    skor = h["skor"]
    b = kuis.bintang(skor)
    ikon, pesan = (("🏆", "Sempurna! Semua benar!") if skor == 100 else ("🏆", "Luar biasa!") if skor >= 90
                   else ("🌟", "Hebat, kamu lulus!") if skor >= kuis.LULUS else ("👍", "Bagus! Sedikit lagi lulus.")
                   if skor >= 50 else ("💪", "Ayo coba lagi, pasti bisa!"))
    animasi = "rayakan" if skor >= 90 else "lompat" if skor >= kuis.LULUS else "angguk" if skor >= 50 else "goyang"
    st.html(f"""<style>
      @keyframes rayakan{{from{{transform:scale(1) rotate(-8deg)}}to{{transform:scale(1.18) rotate(8deg)}}}}
      @keyframes lompat{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-28px)}}}}
      @keyframes angguk{{0%,100%{{transform:rotate(0)}}50%{{transform:rotate(12deg)}}}}
      @keyframes goyang{{0%,100%{{transform:translateX(0)}}25%{{transform:translateX(-10px)}}75%{{transform:translateX(10px)}}}}
      @keyframes bintang{{from{{transform:scale(0) rotate(-90deg)}}to{{transform:scale(1) rotate(0)}}}}
      .hs-ikon{{font-size:96px;display:inline-block;animation:{animasi} .8s ease-in-out infinite alternate}}
      .hs-bintang span{{font-size:54px;color:#DADDE8;display:inline-block}}
      .hs-bintang span.on{{color:#F5B301;animation:bintang .5s cubic-bezier(.3,1.6,.5,1) both}}
    </style>
    <div style="text-align:center">
      <div class="hs-ikon">{ikon}</div><h2 style="margin:4px 0">{pesan}</h2>
      {'<div style="font-weight:900;color:#8A5A00">🏅 Rekor baru!</div>' if h["rekor"] else ''}
      <div><b style="font-size:72px;color:#4C6FFF">{skor}</b><span style="font-size:22px;color:#6B7499">/100</span></div>
      <div class="hs-bintang">{''.join(f'<span class="{"on" if i < b else ""}" style="animation-delay:{.3 + i * .25}s">★</span>' for i in range(3))}</div>
      <p style="font-weight:700">{s['benar']} dari {len(s['soal'])} soal benar · {L['judul']}{' (latihan)' if s['latihan'] else ''}
      {f" · 🔥 {s['maks']} beruntun" if s['maks'] >= 3 else ''}</p></div>""")
    if st.session_state.get("kuis_dirayakan") != id(h):
        st.session_state.kuis_dirayakan = id(h)
        if skor >= kuis.LULUS or h["baru"]:
            st.balloons()
    for baru in h["baru"]:
        with st.container(border=True):
            c1, c2 = st.columns([3, 1], vertical_alignment="center")
            c1.markdown(f"### {baru['ikon']} NAIK LEVEL!\n**{baru['judul']}** sekarang terbuka")
            c2.button("Main ▶", key=f"main_{baru['id']}", on_click=mulai_kuis, args=(baru["id"],), type="primary")
    if h["berikut"]:
        perlu = h["berikut"]["syarat"][1]
        st.caption(f"🔒 {h['berikut']['judul']}: lulus {L['judul']} {h['lulus']}/{perlu}")
        st.progress(min(1.0, h["lulus"] / perlu))
    salah = [q for q, ok in s["riwayat"] if not ok]
    if salah:
        with st.expander(f"📝 Ayo pelajari lagi ({len(salah)} soal belum tepat)", expanded=len(salah) <= 5):
            for n, q in enumerate(salah):
                c1, c2 = st.columns([5, 1], vertical_alignment="center")
                teks = _jawaban_teks(q)
                kunci = q["benar"] if q["jenis"] not in ("susun", "cocok", "lengkapi") else None
                c1.html(f"<b>{html.escape(teks)}</b>" + (ui.spelling_strip(kunci, 36, label=False) if kunci else ""))
                c2.button("🔊", key=f"ulas_{n}", on_click=bicara, args=(q.get("kalimat") or (q["contoh"][0] if q["jenis"] == "awal" else q["benar"]),))
        st.button("🎯 Latih soal yang salah", on_click=latih_salah, width="stretch")
    else:
        st.success("Tidak ada yang salah. Hebat sekali! 🎉")
    st.button("↻ Main lagi (soal baru)", on_click=mulai_kuis, args=(s["level"],), type="primary", width="stretch")
    st.button("Pilih level", on_click=ke_menu_kuis, width="stretch")


def _menu_kuis():
    p = st.session_state.kuis_progres
    total = sum(kuis.bintang(p[L["id"]]["terbaik"]) for L in kuis.LEVEL)
    buka = sum(kuis.terbuka(L, p) for L in kuis.LEVEL)
    c1, c2 = st.columns(2)
    c1.metric("Bintang", f"⭐ {total} / {len(kuis.LEVEL) * 3}", border=True)
    c2.metric("Level terbuka", f"🔓 {buka} / {len(kuis.LEVEL)}", border=True)
    st.caption(f"Selesaikan level untuk membuka level berikutnya. Lulus = skor {kuis.LULUS} ke atas.")
    for n, L in enumerate(kuis.LEVEL, 1):
        pr, terbuka = p[L["id"]], kuis.terbuka(L, p)
        bt = kuis.bintang(pr["terbaik"])
        with st.container(border=True):
            c1, c2 = st.columns([4, 1], vertical_alignment="center")
            if terbuka:
                c1.markdown(f"**{n}. {L['ikon']} {L['judul']}** · {'★' * bt}{'☆' * (3 - bt)}  \n"
                            f"{L['soal']} soal · {L['ket']}"
                            + (f" · terbaik {pr['terbaik']}" if pr["main"] else ""))
                c2.button("Main", key=f"lv_{L['id']}", on_click=mulai_kuis, args=(L["id"],), type="primary", width="stretch")
            else:
                lv, kali = L["syarat"]
                c1.markdown(f"**{n}. 🔒 {L['judul']}**  \nLulus {kuis.LEVEL_ID[lv]['judul']} {kali}× "
                            f"({min(p[lv]['lulus'], kali)}/{kali})")
                c2.button("Terkunci", key=f"lv_{L['id']}", disabled=True, width="stretch")


def halaman_kuis():
    st.session_state.setdefault("kuis_progres", kuis.progres_kosong())
    s = _sesi()
    if s is None:
        _menu_kuis()
    elif s["hasil"]:
        _layar_hasil()
    else:
        _layar_soal()


def _kata_bulat(kata: str, h: str) -> str:
    """Tulisan kata dengan huruf `h` dibulatkan (fitur Eja)."""
    return "".join(
        f'<span style="display:inline-block;min-width:1.25em;border:5px solid #FF6B6B;'
        f'border-radius:50%;color:#E03A3A;margin:0 .04em">{c}</span>' if c == h else html.escape(c)
        for c in kata.upper()
    )


def halaman_eja():
    """Eja per huruf: gambar benda, tulisan kata (huruf dibulatkan), isyarat, lalu gerak bibir."""
    h = st.pills("Pilih huruf", HURUF, default="A", key="eja_huruf", label_visibility="collapsed") or "A"
    kata, gambar = content.CONTOH_KATA.get(h, [(h, "🔤")])[0]
    kartu = (
        f'<div style="text-align:center"><div style="font-weight:800;color:#6B7499">Huruf '
        f'<b style="color:#4C6FFF;font-size:22px">{h}</b></div>'
        f'<div style="font-size:120px;line-height:1.1">{ui.gambar(gambar, 150)}</div>'
        f'<div style="font-size:44px;font-weight:900;letter-spacing:.08em">{_kata_bulat(kata, h)}</div></div>'
    )
    if apk():
        st.html(kartu)
        st.html(ui.spelling_strip(kata, 64))
        mulut.mulut_contoh(h, kata, key="mulut_contoh", size=240)
    else:
        kiri, kanan = st.columns([1.4, 1], gap="large", vertical_alignment="center")
        with kiri:
            st.html(kartu)
            st.html(ui.spelling_strip(kata, 96))
        with kanan:
            st.caption(f"Gerak bibir: “{content.BUNYI[h]['ucap']}”, lalu “{kata.lower()}”")
            mulut.mulut_contoh(h, kata, key="mulut_contoh", size=260)

    st.subheader("Eja kata sendiri")
    teks = st.text_input("Ketik kata atau nama", value="", max_chars=30,
                         icon=":material/edit:").upper().strip()
    kata_list = "".join(c for c in teks if c.isalpha() or c == " ").split()
    if not kata_list:
        st.info("Ketik satu kata untuk melihat urutan isyarat hurufnya.", icon=":material/keyboard:")
        return
    for i, kata in enumerate(kata_list):
        st.subheader(kata)
        if apk():
            st.html(ui.spelling_strip(kata, 76))
            mulut.mulut_eja(kata, key=f"mulut_eja_{i}", size=220)
        else:
            kiri, kanan = st.columns([1, 2.4], gap="large", vertical_alignment="center")
            with kiri:
                mulut.mulut_eja(kata, key=f"mulut_eja_{i}", size=240)
            kanan.html(ui.spelling_strip(kata, 120))


def halaman_kamera():
    st.caption("Fitur lanjutan. Dimuat hanya saat dibutuhkan agar kamus tetap ringan.")
    sub = st.segmented_control("Fitur", ["Kamera", "Suara", "Status model"], default="Kamera",
                               required=True, label_visibility="collapsed")
    if sub == "Kamera":
        if st.toggle("Aktifkan penerjemah kamera"):
            from sibi.camera_tab import render_camera
            render_camera()
    elif sub == "Suara":
        from sibi.camera_tab import render_audio
        render_audio()
    else:
        from sibi.camera_tab import render_status
        render_status()


PAGES = {
    "belajar": halaman_belajar, "kamus": halaman_kamus, "kuis": halaman_kuis,
    "eja": halaman_eja, "kamera": halaman_kamera,
}


def pilih_tampilan():
    st.segmented_control(
        "Tampilan", list(TAMPILAN), format_func=TAMPILAN.get, required=True,
        key="pilih_tampilan", on_change=ganti_tampilan,
    )


def layout_web():
    """Versi website: header lebar, menu tab di atas, konten 2 kolom."""
    with st.container(key="web"):
        st.html(
            '<div class="sb-hero"><span class="sb-hand">🤟</span><div>'
            "<h1>Sahabat Kata</h1>"
            "<p>Belajar isyarat SIBI: kenali bentuk tangan huruf A–Z dan kata-kata pertamamu</p></div></div>"
        )
        st.segmented_control(
            "Menu", list(HALAMAN), format_func=HALAMAN.get, default=st.session_state.halaman,
            required=True, label_visibility="collapsed", key="halaman_web",
            on_change=lambda: buka(st.session_state.halaman_web),
        )
        PAGES[st.session_state.halaman]()
        st.caption("Acuan bentuk tangan: Kamus SIBI resmi Kemendikdasmen (pkplk.kemendikdasmen.go.id/sibi).")
        pilih_tampilan()


def layout_apk():
    """Versi APK / HP: app bar tetap, satu kolom, navigasi di bawah."""
    halaman = st.session_state.halaman
    judul = {k: label for k, _ic, label in NAV_APK}[halaman]
    with st.container(key="apk"):
        st.html(
            f'<div class="sb-appbar"><span class="sb-ic">🤟</span><div>'
            f"<b>Sahabat Kata</b><small>{judul}</small></div></div>"
        )
        PAGES[halaman]()
        st.caption("Acuan bentuk tangan: Kamus SIBI resmi Kemendikdasmen (pkplk.kemendikdasmen.go.id/sibi).")
        pilih_tampilan()
        with st.container(key="bottomnav"):
            for col, (kunci, ikon, label) in zip(st.columns(len(NAV_APK)), NAV_APK):
                col.button(label, key=f"nav_{kunci}", icon=ikon, on_click=buka, args=(kunci,),
                           type="primary" if kunci == halaman else "tertiary", width="stretch")


def main():
    init_state()
    st.html(ui.CSS)
    if apk():
        st.html(ui.CSS_APK)
        layout_apk()
    else:
        layout_web()
    if st.session_state.get("putar"):
        p = st.session_state.putar
        suara.putar(p["teks"], key="putar_suara", ulang_id=p["id"])


main()
