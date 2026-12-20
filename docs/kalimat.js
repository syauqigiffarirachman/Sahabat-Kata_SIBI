// Pengenal isyarat kalimat di kamera: cocokkan gerak anak dengan pola dari video guru (DTW).
// Port sibi/core/kalimat_kamera.py; jaga angka & rumus keduanya tetap sama.
// Pola dibuat oleh tools/buat_templat_kalimat.py dari static/video_kalimat/<nama>.mp4.

export const FPS = 10;
const BOBOT_GERAK = 0.5;
const DIAM = 0.06;

// arah gerak yang tidak bergantung kecepatan: vektor satuan bila bergerak, mengecil ke 0 bila diam
function arah(vx, vy) {
  const v = Math.hypot(vx, vy);
  return v >= DIAM ? [vx / v, vy / v] : [vx / DIAM, vy / DIAM];
}
const AMBANG_BAWAAN = 0.35;

/** landmark MediaPipe (objek {x,y}) -> ciri 42 angka, atau null. `sebelum` = pergelangan frame sebelumnya. */
export function ciriFrame(lm, lebar, tinggi, sebelum) {
  if (!lm || lm.length !== 21 || tinggi <= 0) return null;
  const a = lebar / tinggi;
  const p = lm.map((q) => [(1 - (q.x ?? q[0])) * a, q.y ?? q[1]]);
  const telapak = Math.hypot(p[9][0] - p[0][0], p[9][1] - p[0][1]);
  if (telapak < 1e-6) return null;
  const out = [];
  for (let i = 1; i < 21; i++) out.push((p[i][0] - p[0][0]) / telapak, (p[i][1] - p[0][1]) / telapak);
  if (sebelum) out.push(...arah((p[0][0] - sebelum[0]) / telapak, (p[0][1] - sebelum[1]) / telapak));
  else out.push(0, 0);
  return { ciri: out, pergelangan: p[0] };
}

const laju = (c) => Math.hypot(c[40], c[41]);
const totalGerak = (u) => u.reduce((s, c) => s + laju(c), 0);

export function cerminkan(c) {
  const out = c.slice();
  for (let i = 0; i < 40; i += 2) out[i] = -out[i];
  out[40] = -out[40];
  return out;
}

function biaya(a, b) {
  let s = 0;
  for (let i = 0; i < 40; i++) s += Math.abs(a[i] - b[i]);
  return s / 40 + BOBOT_GERAK * Math.hypot(a[40] - b[40], a[41] - b[41]);
}

/** DTW sub-urutan: kecocokan pola yang berakhir tepat di frame terakhir `urutan` (dibagi panjang pola). */
export function jarakAkhir(pola, urutan) {
  const m = pola.length, n = urutan.length;
  if (!m || !n) return Infinity;
  let sebelum = new Float64Array(n); // boleh mulai di frame mana pun
  for (let i = 0; i < m; i++) {
    const kini = new Float64Array(n).fill(Infinity);
    for (let j = 0; j < n; j++) {
      let terbaik = sebelum[j];
      if (j > 0) terbaik = Math.min(terbaik, kini[j - 1], sebelum[j - 1]);
      kini[j] = biaya(pola[i], urutan[j]) + terbaik;
    }
    sebelum = kini;
  }
  return sebelum[n - 1] / m;
}

/** Dari beberapa tangan terdeteksi, pilih SATU dengan aturan tetap: pergelangan paling kiri di
 * gambar kamera (belum dicerminkan). Isyarat dua tangan (Alamat, Kelas, Terima kasih) jadi tidak
 * melompat-lompat antar-tangan. Aturan sama dipakai tools/buat_templat_kalimat.py. */
export function pilihTangan(daftar) {
  if (!daftar || !daftar.length) return null;
  return daftar.reduce((a, b) => (b[0].x < a[0].x ? b : a));
}

export class PengenalKalimat {
  constructor(templat) {
    this.templat = (templat || []).filter((t) => t.frames && t.frames.length)
      .map((t) => ({ ...t, cermin: t.frames.map(cerminkan) }));
    this.maks = Math.max(0, ...this.templat.map((t) => t.frames.length));
    this.buf = []; this.hilang = 0; this.jeda = 0; this.sebelum = null; this.waktu = -Infinity;
    this.kandidat = null; this.umur = 0; this.diam = 0;
  }

  get siap() { return this.templat.length > 0; }

  /** Panggil tiap frame kamera; diproses paling banyak FPS kali per detik. Hasil: [kata, jarak] atau null. */
  update(lm, lebar, tinggi, now) {
    if (!this.siap || now - this.waktu < 1000 / FPS - 5) return null;
    this.waktu = now;
    const f = lm ? ciriFrame(lm, lebar, tinggi, this.sebelum) : null;
    this.sebelum = f ? f.pergelangan : null;
    return this.langkah(f ? f.ciri : null);
  }

  // Pola yang cocok ditunda sampai tangan berhenti/turun, lalu dipilih pola TERPANJANG yang cocok
  // (agar isyarat pendek tidak memotong isyarat panjang yang berawal serupa).
  putuskan() {
    const [kata, d] = this.kandidat;
    this.kandidat = null; this.umur = 0; this.diam = 0; this.jeda = 8; this.buf = [];
    return [kata, d];
  }

  langkah(ciri) {
    if (this.jeda > 0) { this.jeda--; this.buf = []; return null; }
    if (!ciri) {
      this.hilang++;
      if (this.kandidat) return this.putuskan();
      if (this.hilang > 5) this.buf = [];
      return null;
    }
    this.hilang = 0;
    this.buf.push(ciri);
    const batas = Math.floor(this.maks * 1.6) + 2;
    if (this.buf.length > batas) this.buf = this.buf.slice(-batas);
    for (const t of this.templat) {
      const m = t.frames.length;
      if (this.buf.length < Math.floor(0.6 * m)) continue;
      const akhir = this.buf.slice(-Math.floor(1.6 * m));
      if (totalGerak(akhir) < 0.3 * (t.gerak || 0)) continue;
      const d = Math.min(jarakAkhir(t.frames, akhir), jarakAkhir(t.cermin, akhir));
      const k = this.kandidat;
      if (d <= (t.ambang ?? AMBANG_BAWAAN) && (!k || m > k[2] || (m === k[2] && d < k[1]))) this.kandidat = [t.kata, d, m];
    }
    if (this.kandidat) this.umur++;
    this.diam = laju(ciri) < 0.999 ? this.diam + 1 : 0;
    if (this.kandidat && (this.diam >= 2 || this.umur > Math.floor(1.2 * this.maks))) return this.putuskan();
    return null;
  }

  /** Seberapa penuh jendela gerak (0..1), untuk bilah kemajuan. */
  kemajuan() { return this.maks ? Math.min(1, this.buf.length / this.maks) : 0; }
}
