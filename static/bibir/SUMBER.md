# Sumber foto gerak bibir

Foto `diam, a, i, u, e, o, mbp, tdl, s` (.webp) dibuat dengan generator gambar AI (Canva)
atas permintaan pengembang, 16 Des 2026: satu foto dasar wajah bagian bawah, lalu tiap
bentuk mulut dibuat dari foto dasar yang sama agar wajahnya konsisten. Bukan foto orang
sungguhan. Dipotong 400x400 di sekitar mulut.

Pemetaan bunyi -> foto ada di `FOTO_VISEM` (sibi/mulut.js):
a/h -> a · é/e/k/g -> e · i/y -> i · o -> o · u/w -> u · m/b/p -> mbp ·
t/d/n/l/r -> tdl · s/z/c/j -> s · f/v -> fv · diam -> diam.

`fv.webp` (f/v): generator AI gagal membuat gigi atas di bibir bawah, jadi foto ini dibuat
dari `e.webp` dengan `python tools/buat_foto_fv.py static/bibir/e.webp static/bibir/fv.webp`
(bibir bawah dinaikkan sampai menyentuh gigi atas).
