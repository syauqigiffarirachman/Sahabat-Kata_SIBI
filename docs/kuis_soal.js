// Pembuat soal kuis HP (murni, tanpa DOM): dipakai kuis.js dan diuji ribuan sesi oleh
// tests/test_kuis_hp.py (node). Prinsip (masukan guru & user, 19 Des 2026):
// - semua gambar = foto asli (foto Kamus + foto tangan SIBI), tanpa emoji;
// - soal tidak terlalu mudah: pilihan jawaban dibuat MIRIP (huruf awal sama, bentuk tangan
//   mirip, pola kalimat sama), jadi anak harus benar-benar membaca/melihat, bukan menebak;
// - tapi tetap satu jawaban benar: pasangan foto yang bisa sama-sama benar (mis. foto
//   Keluarga berisi Ayah, foto Gigi yang tersenyum = Senang) tidak pernah jadi pilihan bersama.

export const LEVEL = [
  { id: "huruf", judul: "Kuis Huruf", foto: "foto/A.webp", soal: 10, jenis: ["tangan", "pilihTangan", "awal"] },
  { id: "kata", judul: "Kuis Kata", foto: "foto_kamus/kucing.webp", soal: 15, jenis: ["fotoKata", "kataFoto", "isyaratFoto"], syarat: { level: "huruf", kali: 1 } },
  { id: "seret", judul: "Seret Isyarat", foto: "foto/B.webp", soal: 8, jenis: ["seret"], syarat: { level: "kata", kali: 1 } },
  { id: "kalimat", judul: "Kuis Kalimat", foto: "foto_kamus/senang.webp", soal: 10, jenis: ["cocok", "lengkapi", "susun"], syarat: { level: "kata", kali: 3 } },
];

// Bentuk tangan SIBI yang mirip satu sama lain (pengecoh soal huruf & seret).
export const MIRIP_TANGAN = [
  ["A", "E", "M", "N", "S", "T"], // kepalan
  ["U", "V", "K", "R", "H", "W"], // dua-tiga jari
  ["D", "L", "X", "Z", "G", "I"], // satu jari
  ["C", "O", "F", "E"],           // melengkung
  ["G", "H", "P", "Q"],           // menunjuk ke samping/bawah
  ["I", "J", "Y"],                // kelingking
  ["B", "W", "F"],                // jari tegak rapat
];

// Pasangan yang tidak boleh muncul bersama sebagai pilihan (keduanya bisa dianggap benar
// untuk satu foto). Nama = nama foto Kamus / kata huruf kecil.
const ORANG_SENYUM = ["ayah", "ibu", "kakak", "adik", "kakek", "nenek", "keluarga", "kepala", "rambut", "gigi"];
const ANAK = ["senang", "sedih", "marah", "takut", "sakit", "ngantuk", "lapar", "haus", "kepala", "rambut", "gigi"];
const PASANGAN = [
  ...["ayah", "ibu", "kakak", "adik"].map((x) => ["keluarga", x]),
  ["kakak", "adik"],
  ...ANAK.flatMap((x) => [["kakak", x], ["adik", x]]),
  ...ORANG_SENYUM.map((x) => ["senang", x]),
  ...["rambut", "mata", "telinga", "hidung", "mulut", "gigi", "tangan"].map((x) => ["kepala", x]),
  ["rambut", "tangan"], ["gigi", "mulut"], ["hidung", "mata"], ["ngantuk", "mata"],
  ...["takut", "haus", "ngantuk", "marah"].map((x) => ["tangan", x]),
  ...["ayam", "bebek", "elang", "flamingo"].map((x) => ["burung", x]),
  ["kambing", "domba"],
];
const BENTROK = new Set(PASANGAN.flatMap(([a, b]) => [`${a}|${b}`, `${b}|${a}`]));
export const bentrok = (a, b) => BENTROK.has(`${a.toLowerCase()}|${b.toLowerCase()}`);

// ------------------------------------------------------------ alat bantu
export function acak(a, rng = Math.random) {
  const b = [...a];
  for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(rng() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; }
  return b;
}
export const pecah = (k) => k.replace(/[.,?!]/g, "").split(/\s+/).filter(Boolean);

function giliran(jenis, n, rng) {
  const out = [];
  while (out.length < n) out.push(...acak(jenis, rng));
  return out.slice(0, n);
}

// Kemiripan dua kata: huruf awal sama paling penting, lalu awalan yang sama, huruf yang
// sama, dan panjang yang mirip. Contoh untuk KUCING: KAKI, KAKEK, KELINCI lebih mirip
// daripada APEL.
export function miripKata(a, b) {
  a = a.toLowerCase(); b = b.toLowerCase();
  let awalan = 0;
  while (awalan < Math.min(a.length, b.length) && a[awalan] === b[awalan]) awalan++;
  const sama = [...new Set(a)].filter((h) => b.includes(h)).length;
  return (a[0] === b[0] ? 20 : 0) + awalan * 4 + sama + (Math.abs(a.length - b.length) <= 1 ? 3 : 0);
}

// Pilih n pengecoh dari `calon` (urut paling mirip, sedikit diacak) yang tidak bentrok
// dengan jawaban maupun satu sama lain. `nama(x)` = nama untuk cek bentrok & kembar.
function pengecoh(benar, calon, n, rng, skor, nama = (x) => String(x).toLowerCase()) {
  const nb = nama(benar);
  const urut = calon
    .filter((x) => nama(x) !== nb)
    .map((x) => ({ x, s: skor(x) + rng() * 6 }))
    .sort((p, q) => q.s - p.s)
    .map((p) => p.x);
  const pilih = [];
  for (const x of urut) {
    if (pilih.length >= n) break;
    const nx = nama(x);
    if (bentrok(nb, nx) || pilih.some((y) => nama(y) === nx || bentrok(nama(y), nx))) continue;
    pilih.push(x);
  }
  return pilih;
}

function hurufMirip(h, semua, n, rng, kecuali = []) {
  const grup = acak([...new Set(MIRIP_TANGAN.filter((g) => g.includes(h)).flat())], rng);
  const lain = acak(semua, rng);
  const out = [];
  for (const x of [...grup, ...lain]) {
    if (out.length >= n) break;
    if (x !== h && !kecuali.includes(x) && !out.includes(x)) out.push(x);
  }
  return out;
}

// ------------------------------------------------------------ data
// D = { huruf: ["A",...], kamus: [[kategori, [[kata, foto], ...]], ...],
//       kataLain: ["Bola", ...] (kata benda konkret, hanya untuk pilihan tulisan),
//       kalimat: [[kalimat, foto, kataKunci], ...] }
export function siapkanData(D) {
  const foto = D.kamus.flatMap(([kat, daftar]) => daftar.map(([kata, f]) => ({ kata, foto: f, kat })));
  const adaFoto = new Set(foto.map((x) => x.kata.toLowerCase()));
  const kataLain = [...new Set(D.kataLain.filter((k) => /^[A-Za-z]{3,9}$/.test(k) && !adaFoto.has(k.toLowerCase())))];
  const kat = new Map(foto.map((x) => [x.foto, x.kat]));
  return { huruf: D.huruf, foto, kata: [...foto.map((x) => x.kata), ...kataLain], kalimat: D.kalimat, kat };
}

// ------------------------------------------------------------ pembuat soal
export function buatSoal(id, n, D, rng = Math.random) {
  const L = LEVEL.find((x) => x.id === id);
  const urut = giliran(L.jenis, n, rng);
  if (id === "huruf") return soalHuruf(urut, D, rng);
  if (id === "kata") return ambil(acak(D.foto, rng), n, (it, i) => soalKata(urut[i], it, D, rng));
  if (id === "seret") return acak(D.foto.filter((x) => x.kata.length >= 3 && x.kata.length <= 6), rng).slice(0, n).map((it) => soalSeret(it, D, rng));
  return ambil(acak(D.kalimat, rng), n, (k, i) => soalKalimat(urut[i], k, D, rng));
}

// Ambil n soal; lewati bahan yang tidak punya cukup pilihan sekategori yang tidak bentrok
// (mis. foto Kepala: mata, hidung, mulut, rambut ikut terlihat di fotonya).
function ambil(bahan, n, buatSatu) {
  const out = [];
  for (const b of bahan) {
    if (out.length >= n) break;
    const q = buatSatu(b, out.length);
    if (q) out.push(q);
  }
  return out;
}
// Pilihan jawaban selalu SATU KATEGORI dengan jawabannya (Keluarga, Perasaan, Bagian tubuh,
// Hewan, Buah & sayur), agar anak tidak bingung: soal hewan -> semua pilihan hewan.
const MIN_PENGECOH = 3;
const sekategori = (D, kat) => D.foto.filter((x) => x.kat === kat);

function soalHuruf(urut, D, rng) {
  const semua = D.huruf;
  const fotoAwal = new Map();
  for (const it of acak(D.foto, rng)) { const h = it.kata[0].toUpperCase(); if (!fotoAwal.has(h)) fotoAwal.set(h, it); }
  let sisa = acak(semua, rng);
  return urut.map((jenis) => {
    let h;
    if (jenis === "awal") {
      h = sisa.find((x) => fotoAwal.has(x));
      if (!h) jenis = "tangan";
    }
    if (!h) h = sisa[0];
    sisa = sisa.filter((x) => x !== h);
    if (jenis === "awal") {
      const it = fotoAwal.get(h);
      // pengecoh = huruf lain di kata itu (mis. AYAM -> Y, M): anak harus tahu huruf PERTAMA
      const diKata = acak([...new Set(it.kata.toUpperCase())].filter((x) => x !== h && semua.includes(x)), rng).slice(0, 3);
      const pilihan = acak([h, ...diKata, ...hurufMirip(h, semua, 3 - diKata.length, rng, diKata)], rng);
      return { jenis, benar: h, kata: it.kata, foto: it.foto, pilihan };
    }
    return { jenis, benar: h, pilihan: acak([h, ...hurufMirip(h, semua, 3, rng)], rng) };
  });
}

function soalKata(jenis, it, D, rng) {
  const q = { jenis, benar: it.kata, kata: it.kata, foto: it.foto, kat: it.kat };
  const lain = pengecoh(it, sekategori(D, it.kat), 3, rng, (x) => miripKata(it.kata, x.kata), (x) => x.kata.toLowerCase());
  if (lain.length < MIN_PENGECOH) return null;
  q.pilihan = jenis === "fotoKata" ? acak([it, ...lain], rng).map((x) => x.kata)
    : acak([it, ...lain], rng).map((x) => [x.kata, x.foto]);
  return q;
}

function soalSeret(it, D, rng) {
  const huruf = [...it.kata.toUpperCase()];
  const asal = acak([...new Set(huruf)], rng);
  const pengecohH = [];
  for (const h of asal) {
    if (pengecohH.length >= 2) break;
    const m = hurufMirip(h, D.huruf, 1, rng, [...huruf, ...pengecohH]);
    if (m.length) pengecohH.push(m[0]);
  }
  return { jenis: "seret", benar: it.kata.toUpperCase(), kata: it.kata, foto: it.foto, huruf,
    kepingan: acak([...huruf, ...pengecohH].map((h, i) => ({ h, i })), rng), isi: [] };
}

function soalKalimat(jenis, [kalimat, foto, kunci], D, rng) {
  const kata = pecah(kalimat);
  const j = kata.findIndex((t) => t.toLowerCase() === kunci);
  const kat = D.kat.get(foto);
  const q = { jenis, kalimat, foto, kunci, kata, j, kat };
  const kataKat = sekategori(D, kat).map((x) => x.kata.toLowerCase());
  if (jenis === "cocok") {
    // pengecoh: kalimat sekategori & sepola ("Saya sedih." vs "Saya sakit."), kata kunci paling mirip
    const lain = pengecoh([kalimat, foto, kunci], D.kalimat.filter((x) => D.kat.get(x[1]) === kat), 2, rng,
      ([, , kk]) => miripKata(kunci, kk), ([, , kk]) => kk);
    if (lain.length < 2) return null;
    q.benar = kalimat;
    q.pilihan = acak([kalimat, ...lain.map((x) => x[0])], rng);
  } else if (jenis === "lengkapi") {
    const lain = pengecoh(kunci, kataKat, 3, rng, (k) => miripKata(kunci, k));
    if (lain.length < MIN_PENGECOH) return null;
    q.benar = kata[j];
    q.pilihan = acak([kata[j], ...lain], rng);
  } else {
    const [salah] = pengecoh(kunci, kataKat, 1, rng, (k) => miripKata(kunci, k));
    if (!salah) return null;
    const keping = [...kata, salah.toLowerCase()];
    const benarUrut = kata.map((_, i) => i);
    let ac = acak(keping.map((_, i) => i), rng);
    while (ac.slice(0, kata.length).join() === benarUrut.join()) ac = acak(ac, rng);
    q.keping = keping;
    q.acak = ac;
    q.susun = [];
    q.benar = kata.join(" ");
  }
  return q;
}
