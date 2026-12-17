# Sahabat Kata — aplikasi Android (APK)

Aplikasi HP ini adalah versi offline dari Sahabat Kata: Belajar huruf (foto tangan,
wajah bicara + suara manusia), Kamus kata, Kuis, Eja kata, serta Kamera & suara
(isyarat → teks dan suara/teks → isyarat). Semuanya berjalan di HP tanpa internet.

## Pasang di HP

1. Salin `dist/IsyaratSIBI-1.1.0.apk` ke HP (kabel USB, Google Drive, atau WhatsApp ke diri sendiri).
2. Buka file APK di HP. Bila diminta, izinkan **Instal aplikasi tidak dikenal** untuk aplikasi
   yang dipakai membuka file (mis. File Manager / Chrome).
3. Buka **Sahabat Kata**. Izin kamera diminta saat fitur Kamera dipakai, izin mikrofon saat tombol *Bicara* dipakai.

Syarat: Android 8.0 ke atas. Suara huruf & contoh kata sudah ada di dalam APK; kata lain
memakai suara Bahasa Indonesia bawaan HP (Google TTS). Fitur *Bicara* memakai pengenal
suara Google (butuh internet, atau paket bahasa Indonesia offline).

## Susunan

| Bagian | Isi |
|---|---|
| `mobile/www/` | Kode aplikasi HP (HTML/CSS/JS): `app.js`, `kamera.js`, `suara.js` |
| `sibi/mulut.js`, `sibi/mulut.css` | Wajah bicara, dipakai bersama dengan versi Streamlit |
| `mobile/vendor/` | MediaPipe Tasks Vision 0.10.14 (Apache 2.0) dan font Nunito (OFL) |
| `android/app/src/main/java/.../MainActivity.java` | WebView, penyaji aset offline, jembatan TTS / pengenal suara / getar |
| `android/app/src/main/assets/www/` | **Dibuat otomatis** oleh `tools/build_mobile.py` (jangan diedit) |

## Build ulang APK

```bash
python tools/build_model_mobile.py   # hanya bila dataset huruf berubah
python tools/build_suara.py          # hanya bila huruf/contoh kata berubah
python tools/build_mobile.py         # rakit aset ke android/app/src/main/assets/www
cd android
gradle assembleRelease               # butuh JDK 17 + Android SDK 34
```

Hasil: `android/app/build/outputs/apk/release/app-release.apk`.

Di komputer pengembang ini alatnya ada di `D:\android-tools` (JDK 17, Gradle 8.7, Android SDK):

```bash
set JAVA_HOME=D:\android-tools\jdk17
set GRADLE_USER_HOME=D:\android-tools\gradle-home
D:\android-tools\gradle-8.7\bin\gradle assembleRelease
```

APK buatan GitHub Actions memakai `versionCode` = nomor build + 2, jadi selalu lebih
tinggi dari build lokal (bawaan `versionCode 2`). Untuk build lokal yang harus menimpa
APK dari GitHub, beri nomor yang lebih besar: `gradle assembleRelease -PkodeVersi=999`.

## APK otomatis dari GitHub

`.github/workflows/build-apk.yml` membangun APK setiap ada push ke `main` yang mengubah isi
aplikasi HP (kode `mobile/`, konten `sibi/content.py`, gambar/foto/suara di `static/`,
dataset `training/dataset/`, proyek `android/`). Push yang hanya mengubah README, tes,
`docs/`, atau versi Streamlit (`app.py`) tidak memicu build.

- Unduh APK di halaman **Releases → "Sahabat Kata APK terbaru"**. Rilis ini diganti setiap
  build (tidak menumpuk); nama file memuat tanggal dan kode commit, mis.
  `SahabatKata-2026-12-17-b354b2e.apk`.
- Bila dataset kamera berubah, model huruf HP dilatih ulang otomatis, lalu
  `mobile/www/model/huruf.json` dan `docs/` di-commit balik oleh `github-actions[bot]`.
  Jalankan `git pull` setelahnya.
- Build juga bisa dijalankan manual: tab **Actions → Build APK → Run workflow**.

### Isi Secrets kunci tanda tangan (sekali saja, oleh pemilik repo)

Tanpa Secrets, APK tetap dibuat tetapi bertanda tangan debug (tidak bisa menimpa APK
rilis di HP). Buka **Settings → Secrets and variables → Actions → New repository secret**
dan buat empat secret:

| Nama | Isi |
|---|---|
| `KEYSTORE_BASE64` | isi `sibi-rilis.jks` dalam base64 (perintah di bawah) |
| `KEYSTORE_PASSWORD` | nilai `storePassword` di `android/keystore.properties` |
| `KEY_ALIAS` | nilai `keyAlias` |
| `KEY_PASSWORD` | nilai `keyPassword` |

Salin base64 kunci ke clipboard (PowerShell, dari folder repo):

```powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes("android\sibi-rilis.jks")) | Set-Clipboard
```

Secrets terenkripsi, tidak terlihat oleh kolaborator, dan tidak dikirim ke fork.

## Kunci tanda tangan (PENTING)

APK rilis ditandatangani dengan `android/sibi-rilis.jks`; kata sandinya ada di
`android/keystore.properties`. **Simpan cadangan kedua file ini di tempat aman dan jangan
dibagikan.** Pembaruan aplikasi di HP yang sudah terpasang hanya bisa dipasang bila
ditandatangani dengan kunci yang sama.
