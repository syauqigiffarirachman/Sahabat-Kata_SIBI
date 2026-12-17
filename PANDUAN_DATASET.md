# Panduan Mengambil & Mengirim Dataset lewat GitHub (tanpa VS Code)

Dataset kamera Sahabat Kata ada di folder
[`training/dataset/`](training/dataset) di GitHub: 26 file `A.csv` sampai `Z.csv`
(±1,2 MB per file). Setiap file berisi rekaman titik-titik tangan untuk satu huruf.

Ada dua cara. Pilih salah satu:

| | **Cara 1: Browser** | **Cara 2: GitHub Desktop** |
|---|---|---|
| Perlu instal | Tidak ada | GitHub Desktop |
| Cocok untuk | Ambil/kirim beberapa file sesekali | Sering menambah data |
| Mengetik perintah | Tidak | Tidak |

> Untuk **mengirim** data, akun GitHub Anda harus sudah diundang sebagai kolaborator
> oleh pemilik repo (cek email undangan dari GitHub, lalu klik **Accept invitation**).
> Untuk sekadar **mengambil** data, tidak perlu akun karena repo ini publik.

---

## Cara 1: Lewat browser saja

Buka repo: **https://github.com/syauqigiffarirachman/Sahabat-Kata_SIBI**

### 1A. Mengambil SATU file dataset

1. Di halaman repo, klik folder **`training`**, lalu **`dataset`**.
2. Klik nama file yang diinginkan, misalnya **`L.csv`**.
3. Di kanan atas isi file, klik ikon **unduh** (panah ke bawah, tulisannya
   *"Download raw file"*).
4. File tersimpan di folder **Downloads** komputer Anda.

### 1B. Mengambil SEMUA dataset sekaligus

1. Di halaman utama repo, klik tombol hijau **`<> Code`**.
2. Pilih **Download ZIP**.
3. Buka file ZIP yang terunduh (klik kanan → **Extract All…**).
4. Dataset ada di folder `Sahabat-Kata_SIBI-main\training\dataset\`.

> ZIP berisi seluruh proyek (±50 MB), bukan hanya dataset. Yang dipakai cukup
> folder `training\dataset`.

### 1C. Mengirim dataset baru / yang diperbarui

1. Masuk (login) ke GitHub dengan akun yang sudah jadi kolaborator.
2. Buka folder **`training` → `dataset`** di repo.
3. Klik tombol **Add file** (kanan atas) → **Upload files**.
4. Seret (*drag*) file CSV dari komputer ke kotak upload, atau klik **choose your files**.
   - Nama file **harus huruf kapital + `.csv`**, misalnya `L.csv`, `M.csv`.
   - File dengan nama yang sama **akan menggantikan** file lama di GitHub.
5. Gulir ke bawah, di kotak **Commit changes** tulis keterangan singkat, misalnya
   `Tambah rekaman huruf L dan M`.
6. Pastikan terpilih **Commit directly to the `main` branch**.
7. Klik tombol hijau **Commit changes**. Selesai.

---

## Cara 2: Lewat GitHub Desktop (aplikasi, tanpa mengetik perintah)

### 2A. Persiapan (sekali saja)

1. Unduh dan pasang **GitHub Desktop**: https://desktop.github.com
2. Buka GitHub Desktop → **Sign in to GitHub.com** → login dengan akun GitHub Anda.
3. Menu **File → Clone repository…** → tab **URL**, isi:
   ```
   https://github.com/syauqigiffarirachman/Sahabat-Kata_SIBI
   ```
4. Pada **Local path**, pilih folder penyimpanan (misalnya `D:\`), lalu klik **Clone**.
5. Tunggu sampai selesai. Dataset ada di
   `D:\Sahabat-Kata_SIBI\training\dataset\`.
   (Klik **Show in Explorer** di GitHub Desktop untuk membuka foldernya.)

### 2B. Mengambil dataset terbaru (setiap kali mau mulai)

1. Buka GitHub Desktop, pastikan **Current repository** = `Sahabat-Kata_SIBI`.
2. Klik **Fetch origin** di bagian atas.
3. Bila tombolnya berubah menjadi **Pull origin**, klik lagi. Dataset di komputer
   sekarang sama dengan yang ada di GitHub.

### 2C. Menambah data lalu mengirimnya

1. Taruh atau rekam file CSV baru ke folder `training\dataset\`
   (cara merekam: lihat [PANDUAN_REKAM.md](PANDUAN_REKAM.md)).
2. Kembali ke GitHub Desktop. Di panel kiri **Changes** akan muncul file yang
   berubah, misalnya `training/dataset/L.csv`.
   - Centang **hanya** file di `training/dataset/`. Hilangkan centang file lain
     bila ada.
3. Di kiri bawah, isi **Summary**, misalnya `Tambah rekaman huruf L`.
4. Klik **Commit to main**.
5. Klik **Push origin** di bagian atas. Selesai.

> Bila muncul pesan bahwa ada perubahan baru di GitHub, klik **Pull origin** dulu,
> lalu **Push origin** lagi.

---

## Setelah dataset terkirim (otomatis)

Tidak perlu melakukan apa-apa lagi. Sekitar 2–3 menit kemudian GitHub otomatis:

1. Melatih ulang model pengenal huruf dari dataset terbaru.
2. Membuat APK baru di **Releases → "Sahabat Kata APK terbaru"**:
   https://github.com/syauqigiffarirachman/Sahabat-Kata_SIBI/releases/tag/apk-terbaru
3. Memperbarui versi web:
   https://syauqigiffarirachman.github.io/Sahabat-Kata_SIBI/

Prosesnya bisa dilihat di tab **Actions** repo (centang hijau = berhasil,
silang merah = gagal; kabari pemilik repo bila gagal).

> Pengguna GitHub Desktop: setelah proses ini selesai, klik **Fetch origin → Pull
> origin** sekali lagi agar model terbaru ikut tersimpan di komputer Anda.

---

## Yang perlu diperhatikan

- **Jangan mengubah isi kolom** file CSV dengan Excel lalu menyimpannya; Excel bisa
  merusak format angka. Kirim file apa adanya dari hasil rekaman.
- **Satu huruf = satu file.** Merekam ulang huruf yang sama akan menimpa file
  lamanya.
- **Jangan menghapus** file huruf lain yang tidak Anda rekam.
- **Jangan mengunggah ke folder lain** (misalnya `docs/` atau folder utama); hanya ke
  `training/dataset/`.
- Model dan APK hanya diperbarui otomatis bila yang berubah ada di folder
  `training/dataset/`.
