# Sumber foto tangan

Foto `A.webp` … `Z.webp` diambil dari dataset **asl_letters** oleh EitanG98 di Hugging Face:
https://huggingface.co/datasets/EitanG98/asl_letters

Lisensi dataset: **Unlicense** (domain publik), jadi bebas dipakai, diubah, dan dibagikan.

Pengolahan: satu foto terbaik dipilih per huruf, dipotong di sekitar tangan memakai
anotasi kotak dataset, latar belakang dihapus (rembg, model isnet-general-use / u2net),
lalu disimpan sebagai WebP transparan 512×512.

## Penyesuaian dengan Kamus SIBI resmi

Acuan benar/salah: Kamus SIBI Kemendikdasmen, https://pkplk.kemendikdasmen.go.id/sibi/kosakata
(daftar isyarat abjad). Sebagian besar huruf ASL sama dengan SIBI, kecuali:

- **G** — dibuat dari foto Q yang diputar 90° (di SIBI, Q = bentuk G menghadap ke bawah).
- **J** — foto I + panah lengkung (di SIBI, J = bentuk I yang kelingkingnya diayun).
- **Z** — foto Z (telunjuk tegak) + jejak huruf Z berpanah.
- **T** — bentuk SIBI (ibu jari tegak, telunjuk menekuk menutup ujungnya, jari lain mengepal).
  Foto dibuat dengan Canva AI (19 Des 2026), dicek bentuknya dengan Kamus SIBI, lalu diolah
  `tools/olah_foto.py`. Foto T ASL lama disimpan di `asli/T.webp`. Bila guru punya foto T
  sendiri, ganti dengan `python tools/olah_foto.py foto_T.jpg T`.

G, J, Z dibuat oleh `python tools/foto_sibi.py`; foto ASL aslinya ada di `asli/`.
