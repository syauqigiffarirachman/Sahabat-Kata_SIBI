# Gambar situasi kata (static/gambar)

Dipakai bila tidak ada emoji yang menggambarkan makna kata dengan pas (masukan guru SLB:
"gambar yang merepresentasikan kata/situasi"). Di sibi/content.py ditulis `"img:<nama>"`.

- Sumber: dibuat dengan Canva AI (generate-image), gaya "cute flat cartoon, plain white
  background, no text", lalu diekspor 640px dan dikecilkan ke 320x320 webp.
- Daftar: bantal, belajar, duduk, ember, gelas, gosok_gigi, handuk, haus, jendela, kenyang, kepala,
  lapar, lem, main, makan, sandal, sikat_gigi,
  meja, minum, papan_tulis, penghapus, perut, rambut, wajah, xilofon.
- Juga dipakai untuk emoji baru (Emoji 13+: 🩴 🪣 🪟 🪥 🛝) yang tidak tampil di HP lama.
- Desain Canva: DAHd5lNkztQ, DAHd5sdXJsw, dan satu lagi untuk 6 gambar tambahan.

Menambah gambar: simpan `<nama>.webp` (persegi, latar putih) di folder ini, tulis
`"img:<nama>"` di content.py, lalu jalankan `python tools/build_mobile.py --web`.
