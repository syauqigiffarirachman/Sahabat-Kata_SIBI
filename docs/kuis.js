// Kuis bertingkat untuk anak SD Tuli: Huruf -> Kata -> Seret isyarat -> Kalimat.
// Revisi 19 Des 2026 (user): soal dibuat VISUAL dengan sedikit tulisan.
// - tidak ada kalimat perintah ("Huruf apa ini?"): gambar besar di atas, panah, lalu pilihan;
//   soal pertama tiap jenis diberi lingkaran berdenyut yang menunjukkan cara menjawab;
// - semua gambar foto asli (foto Kamus + foto tangan SIBI), tanpa emoji;
// - pilihan jawaban dibuat mirip agar tidak mudah ditebak (lihat kuis_soal.js).
// Selesai sesi: skor, bintang, maskot, bunyi, getar, ulasan soal salah.
import { LEVEL, buatSoal as buat, siapkanData, acak } from "./kuis_soal.js";
import { ucapkanUrut, diam } from "./suara.js";

export const LULUS = 70; // skor minimal untuk "lulus" satu sesi

const bintang = (skor) => (skor >= 90 ? 3 : skor >= LULUS ? 2 : skor >= 50 ? 1 : 0);
const fk = (f) => `foto_kamus/${f}.webp`;

let A = null;   // alat dari app.js
let el = null;  // wadah halaman
let sesi = null;
let D = null;   // data soal (dari konten)

// ------------------------------------------------------------ progres (disimpan)
function progres() {
  const p = A.simpan.ambil("kuisProgres", {});
  for (const L of LEVEL) p[L.id] = Object.assign({ main: 0, lulus: 0, terbaik: 0 }, p[L.id]);
  return p;
}
function terbuka(L, p) {
  return !L.syarat || p[L.syarat.level].lulus >= L.syarat.kali;
}

function data() {
  if (!D) {
    D = siapkanData({
      huruf: A.K.huruf.map((x) => x.h),
      kamus: A.K.kamus,
      kataLain: Object.values(A.K.contoh).flat().map((x) => x[0]),
      kalimat: A.K.kuisKalimat,
    });
  }
  return D;
}

// ------------------------------------------------------------ bunyi, suara & getar
// Efek bunyi dibuat langsung (WebAudio, tanpa file); suara pemandu = file suara manusia
// (content.SUARA_KUIS). Tombol 🔊/🔇 di atas soal mematikan keduanya (disimpan).
let ctx = null;
const bisu = () => A.simpan.ambil("kuisBisu", false);
function nada(urutan, tipe = "triangle") {
  if (bisu()) return;
  try {
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
    let t = ctx.currentTime + 0.02;
    for (const [f, d] of urutan) {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.type = tipe; o.frequency.value = f;
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(0.25, t + 0.02);
      g.gain.exponentialRampToValueAtTime(0.0001, t + d);
      o.connect(g).connect(ctx.destination);
      o.start(t); o.stop(t + d + 0.05);
      t += d * 0.9;
    }
  } catch (e) { /* perangkat tanpa audio */ }
}
const acak1 = (a) => a[Math.floor(Math.random() * a.length)];
/** Ucapkan kalimat pemandu jenis `jenis` (acak), lalu teks lain (mis. jawabannya). */
function pemandu(jenis, ...lalu) {
  if (bisu()) return;
  const d = (A.K.suaraKuis || {})[jenis] || [];
  ucapkanUrut([d.length ? acak1(d) : "", ...lalu]);
}
const NOT = [523, 587, 659, 698, 784, 880, 988, 1047]; // tangga nada C: keping ke-n berbunyi makin tinggi
const bunyiKeping = (n) => nada([[NOT[Math.min(n, NOT.length - 1)], 0.14]], "sine");
const bunyiAmbil = () => nada([[880, 0.06]], "square");
const bunyiSoal = () => nada([[784, 0.08], [1047, 0.12]], "sine");
const getar = (pola) => { try { navigator.vibrate && navigator.vibrate(pola); } catch (e) { /* abaikan */ } };
const bunyiBenar = () => { nada([[660, 0.12], [880, 0.18]]); getar(40); };
const bunyiSalah = () => { nada([[300, 0.18], [220, 0.25]], "sine"); getar([60, 40, 60]); };
function bunyiSelesai(skor) {
  if (skor >= 90) { nada([[523, 0.14], [659, 0.14], [784, 0.14], [1047, 0.4]]); getar([120, 60, 120, 60, 400]); }
  else if (skor >= LULUS) { nada([[523, 0.15], [659, 0.15], [784, 0.35]]); getar([120, 60, 300]); }
  else if (skor >= 50) { nada([[523, 0.2], [587, 0.3]]); getar(250); }
  else { nada([[392, 0.25], [349, 0.25], [392, 0.35]], "sine"); getar([200, 100, 200]); }
}

// Percikan bintang kecil di jawaban yang benar.
function percik(target) {
  if (!target) return;
  const r = target.getBoundingClientRect();
  for (let i = 0; i < 10; i++) {
    const s = document.createElement("span");
    s.className = "percik";
    s.textContent = i % 2 ? "✦" : "★";
    const sudut = (i / 10) * Math.PI * 2;
    s.style.left = `${r.left + r.width / 2}px`;
    s.style.top = `${r.top + r.height / 2}px`;
    s.style.setProperty("--dx", `${Math.cos(sudut) * 70}px`);
    s.style.setProperty("--dy", `${Math.sin(sudut) * 50}px`);
    document.body.appendChild(s);
    setTimeout(() => s.remove(), 800);
  }
}

function hujan(simbol, jumlah = 24) {
  const k = document.createElement("div");
  k.className = "konfeti";
  for (let i = 0; i < jumlah; i++) {
    const s = document.createElement("span");
    s.textContent = simbol[i % simbol.length];
    s.style.left = `${Math.random() * 100}%`;
    s.style.animationDelay = `${Math.random() * 0.6}s`;
    k.appendChild(s);
  }
  document.body.appendChild(k);
  setTimeout(() => k.remove(), 3000);
}

// ------------------------------------------------------------ layar: pilih level
function menu() {
  sesi = null;
  const p = progres();
  el.innerHTML = `
    <div class="kuis-menu">
      <div class="sapa"><img src="maskot/lebah-kuncir.webp" alt="" width="84" height="83" aria-hidden="true">
        <p>Ayo main kuis!</p></div>
      <div class="ringkas"><span>⭐ ${LEVEL.reduce((s, L) => s + bintang(p[L.id].terbaik), 0)} / ${LEVEL.length * 3}</span>
        <span>🔓 ${LEVEL.filter((L) => terbuka(L, p)).length} / ${LEVEL.length}</span></div>
      ${LEVEL.map((L, i) => {
        const pr = p[L.id], buka = terbuka(L, p);
        const sy = L.syarat ? LEVEL.find((x) => x.id === L.syarat.level) : null;
        const kunci = sy ? `<span class="lv-kunci">🔒 <img src="${sy.foto}" alt="${sy.judul}"> ${Math.min(p[sy.id].lulus, L.syarat.kali)}/${L.syarat.kali}</span>` : "";
        return `<button type="button" class="level ${buka ? "" : "terkunci"}" data-level="${L.id}" ${buka ? "" : "disabled"}>
          <span class="lv-no">${i + 1}</span>
          <span class="lv-foto" aria-hidden="true"><img src="${L.foto}" alt=""></span>
          <span class="lv-teks"><b>${L.judul}</b>${buka ? "" : kunci}</span>
          <span class="lv-bintang" aria-label="${bintang(pr.terbaik)} bintang">${"★".repeat(bintang(pr.terbaik))}${"☆".repeat(3 - bintang(pr.terbaik))}</span>
        </button>`;
      }).join("")}
    </div>`;
  el.querySelector(".kuis-menu").addEventListener("click", (e) => {
    const b = e.target.closest("button[data-level]");
    if (b && !b.disabled) mulaiSesi(b.dataset.level);
  });
}

function sesiBaru(L, soal, latihan = false) {
  sesi = { L, soal, no: 0, benar: 0, jawab: null, riwayat: [], beruntun: 0, maksBeruntun: 0, latihan, lihat: new Set() };
  tampilSoal();
  window.scrollTo(0, 0);
}

// Latihan ulang soal yang salah: salinan bersih dari soalnya, tidak dihitung ke level.
function latihSalah(daftar) {
  const soal = acak(daftar.map(({ q }) => ({ ...q, susun: [], isi: [] })));
  sesiBaru(sesi.L, soal, true);
}

function mulaiSesi(id) {
  const L = LEVEL.find((x) => x.id === id);
  sesiBaru(L, buat(id, L.soal, data()));
  A.simpan.taruh("jenisKuis", id);
  pemandu("mulai");
}

// ------------------------------------------------------------ layar: soal
function kepala() {
  const { L, no, soal } = sesi;
  return `<div class="sesi-atas">
      <button type="button" class="btn kecil-btn" id="keluar" aria-label="Keluar dari kuis">✕</button>
      <img class="sesi-foto" src="${L.foto}" alt="${L.judul}${sesi.latihan ? " (latihan)" : ""}">
      <div class="kemajuan" aria-hidden="true"><i style="width:${(no / soal.length) * 100}%"></i></div>
      <b class="sesi-no">${no + 1}/${soal.length}</b>
      <button type="button" class="btn kecil-btn" id="bisu" aria-label="${bisu() ? "Nyalakan suara" : "Matikan suara"}">${bisu() ? "🔇" : "🔊"}</button>
    </div>`;
}

const tangan = (h, kelas = "") => `<img class="${kelas}" src="${A.foto(h)}" alt="Isyarat huruf" draggable="false">`;
const foto = (f, kelas = "") => `<img class="${kelas}" src="${fk(f)}" alt="" draggable="false">`;
const panah = '<div class="panah-soal" aria-hidden="true">▼</div>';
// kata dengan huruf pertamanya dibulatkan (sama seperti fitur Eja)
const bulatAwal = (kata) => `<span class="bulat">${A.esc(kata[0])}</span>${A.esc(kata.slice(1))}`;

function tombolOpsi(q, daftar, kelas) {
  return `<div class="pilihan ${kelas}">${daftar.map(([isi, nilai, label]) => {
    let k = "btn";
    if (sesi.jawab != null) { if (nilai === q.benar) k += " benar"; else if (nilai === sesi.jawab) k += " salah"; }
    return `<button type="button" class="${k}" data-j="${A.esc(nilai)}" ${label ? `aria-label="${A.esc(label)}"` : ""} ${sesi.jawab != null ? "disabled" : ""}>${isi}</button>`;
  }).join("")}</div>`;
}

function tampilSoal() {
  const q = sesi.soal[sesi.no];
  const sudah = sesi.jawab != null;
  let badan = "";
  switch (q.jenis) {
    case "tangan": // foto tangan -> huruf
      badan = `<div class="stim"><div class="kotak-tangan soal">${tangan(q.benar)}</div></div>${panah}
        ${tombolOpsi(q, q.pilihan.map((h) => [h, h]), "huruf-opsi")}`;
      break;
    case "pilihTangan": // huruf -> foto tangan
      badan = `<div class="stim"><div class="huruf-soal">${q.benar}</div></div>${panah}
        ${tombolOpsi(q, q.pilihan.map((h) => [tangan(h), h, "Isyarat huruf"]), "foto-opsi")}`;
      break;
    case "awal": // foto benda -> isyarat huruf pertamanya
      badan = `<div class="stim">${foto(q.foto, "foto-soal")}
          <div class="eja-kata">${sudah ? bulatAwal(q.kata.toUpperCase()) : `<span class="bulat">?</span>${A.esc(q.kata.slice(1).toUpperCase())}`}</div></div>${panah}
        ${tombolOpsi(q, q.pilihan.map((h) => [tangan(h), h, "Isyarat huruf"]), "foto-opsi")}`;
      break;
    case "fotoKata": // foto -> tulisan kata
      badan = `<div class="stim">${foto(q.foto, "foto-soal")}</div>${panah}
        ${tombolOpsi(q, q.pilihan.map((k) => [A.esc(k.toUpperCase()), k]), "kata-opsi")}`;
      break;
    case "kataFoto": // tulisan kata -> foto
      badan = `<div class="stim"><div class="kata-soal">${A.esc(q.kata.toUpperCase())}</div></div>${panah}
        ${tombolOpsi(q, q.pilihan.map(([k, f]) => [foto(f), k, "Foto"]), "gambar-opsi")}`;
      break;
    case "isyaratFoto": // ejaan isyarat -> foto
      badan = `<div class="stim">${A.strip(q.kata, 46, false)}</div>${panah}
        ${tombolOpsi(q, q.pilihan.map(([k, f]) => [foto(f), k, "Foto"]), "gambar-opsi")}`;
      break;
    case "seret":
      badan = soalSeret(q);
      break;
    case "cocok": // foto -> kalimat
      badan = `<div class="stim">${foto(q.foto, "foto-soal")}</div>${panah}
        ${tombolOpsi(q, q.pilihan.map((k) => [A.esc(k), k]), "kalimat-opsi")}`;
      break;
    case "lengkapi": { // foto + kalimat berlubang -> kata
      const kal = q.kata.map((t, j) => (j === q.j ? (sudah ? `<b class="isi">${A.esc(t)}</b>` : "<u>?</u>") : A.esc(t))).join(" ");
      badan = `<div class="stim">${foto(q.foto, "foto-soal")}<div class="soal-kalimat">${kal}</div></div>${panah}
        ${tombolOpsi(q, q.pilihan.map((k) => [A.esc(k), k]), "kata-opsi")}`;
      break;
    }
    default: { // susun: foto -> susun kata (ada 1 kata pengecoh)
      const kotak = q.kata.map((_, i) => {
        const j = q.susun[i];
        return `<span class="slot-kata ${j != null ? "terisi" : ""}">${j != null ? A.esc(q.keping[j]) : ""}</span>`;
      }).join("");
      badan = `<div class="stim">${foto(q.foto, "foto-soal")}</div>
        <div class="susun-baris">${kotak}</div>${panah}
        <div class="susun-pilihan">${q.acak.map((j) => `<button type="button" class="btn" data-s="${j}" ${sudah || q.susun.includes(j) ? "disabled" : ""}>${A.esc(q.keping[j])}</button>`).join("")}</div>
        ${q.susun.length && !sudah ? '<button type="button" class="btn lebar" id="ulang" aria-label="Ulangi" style="margin-top:8px">↺</button>' : ""}`;
    }
  }
  el.innerHTML = `${kepala()}<div class="soal j-${q.jenis}" data-jenis="${q.jenis}">${badan}</div><div id="umpan"></div>`;
  el.querySelector("#keluar").onclick = () => { diam(); menu(); }; // keluar: sesi ini tidak dihitung
  el.querySelector("#bisu").onclick = (e) => {
    A.simpan.taruh("kuisBisu", !bisu());
    if (bisu()) diam();
    e.currentTarget.textContent = bisu() ? "🔇" : "🔊";
    e.currentTarget.setAttribute("aria-label", bisu() ? "Nyalakan suara" : "Matikan suara");
  };

  el.querySelectorAll("button[data-j]").forEach((b) => { b.onclick = () => jawab(b.dataset.j); });
  el.querySelectorAll("button[data-s]").forEach((b) => {
    b.onclick = () => {
      q.susun.push(Number(b.dataset.s));
      bunyiKeping(q.susun.length - 1);
      if (q.susun.length === q.kata.length) jawab(q.susun.map((j) => q.keping[j]).join(" "));
      else tampilSoal();
    };
  });
  const ulang = el.querySelector("#ulang");
  if (ulang) ulang.onclick = () => { q.susun = []; tampilSoal(); };
  if (q.jenis === "seret" && !sudah) pasangSeret(q);
  if (sudah) umpan(q);
  else {
    petunjuk(q);
    if (sesi.bunyiNo !== sesi.no) { sesi.bunyiNo = sesi.no; if (sesi.no > 0) bunyiSoal(); }
  }
}

// Petunjuk tanpa tulisan: lingkaran berdenyut di pilihan pertama (atau keping pertama untuk
// seret/susun), hanya pada soal pertama tiap jenis di satu sesi dan sampai anak menyentuh layar.
function petunjuk(q) {
  if (sesi.lihat.has(q.jenis) || (q.susun && q.susun.length) || (q.isi && q.isi.some(Boolean))) return;
  sesi.lihat.add(q.jenis);
  const sasaran = el.querySelector(".pilihan button, .keping-wadah .keping, .susun-pilihan button");
  if (!sasaran) return;
  const t = document.createElement("span");
  t.className = `tunjuk ${q.jenis === "seret" ? "seret" : ""}`;
  t.setAttribute("aria-hidden", "true");
  sasaran.appendChild(t);
  const hapus = () => { t.remove(); el.removeEventListener("pointerdown", hapus); };
  el.addEventListener("pointerdown", hapus);
}

function jawab(nilai) {
  if (sesi.jawab != null) return;
  const q = sesi.soal[sesi.no];
  sesi.jawab = nilai;
  sesi.ok = q.jenis === "susun" ? nilai === q.benar
    : A.kunci(nilai) === A.kunci(q.benar) && nilai.split(" ").length === q.benar.split(" ").length;
  sesi.riwayat.push({ q, ok: sesi.ok });
  if (sesi.ok) {
    sesi.benar += 1;
    sesi.beruntun += 1;
    sesi.maksBeruntun = Math.max(sesi.maksBeruntun, sesi.beruntun);
    if (sesi.beruntun >= 3) { nada([[660, 0.1], [880, 0.1], [1175, 0.22]]); getar([40, 40, 80]); } else bunyiBenar();
  } else { sesi.beruntun = 0; bunyiSalah(); }
  const kata = ulasSoal(q).dengar;
  setTimeout(() => {
    if (sesi && sesi.soal[sesi.no] === q) pemandu(!sesi.ok ? "salah" : sesi.beruntun >= 3 && sesi.beruntun % 3 === 0 ? "beruntun" : "benar", kata);
  }, 350);
  tampilSoal();
  if (sesi.ok) percik(el.querySelector(".pilihan button.benar, .susun-baris, .slot-baris"));
}

// Umpan balik tanpa banyak tulisan: tanda ✔/✖ besar + kartu jawaban yang benar.
function umpan(q) {
  const ok = sesi.ok, u = ulasSoal(q);
  const api = ok && sesi.beruntun >= 3 ? `<div class="beruntun">🔥 ${sesi.beruntun}</div>` : "";
  const terakhir = sesi.no === sesi.soal.length - 1;
  $("#umpan", el).innerHTML = `<div class="umpan ${ok ? "ok" : "no"}">
      <span class="tanda" aria-label="${ok ? "Benar" : "Belum tepat"}">${ok ? "✔" : "✖"}</span>
      <span class="jawaban-gbr">${u.gambar}</span>
      <span class="jawaban-isi"><b>${u.html}</b>${u.isyarat}</span>
    </div>${api}
    <button type="button" class="btn utama lebar lanjut" id="lanjut" aria-label="${terakhir ? "Lihat skor" : "Soal berikutnya"}">${terakhir ? "🏁" : "▶"}</button>`;
  // kartu jawaban & tombol lanjut langsung terlihat tanpa harus menggulir
  const lanjut = $("#lanjut", el);
  requestAnimationFrame(() => { if (lanjut.isConnected) lanjut.scrollIntoView({ behavior: "smooth", block: "end" }); });
  $("#lanjut", el).onclick = () => {
    if (terakhir) return selesai();
    sesi.no += 1;
    sesi.jawab = null;
    tampilSoal();
    window.scrollTo(0, 0);
  };
}
const $ = (s, r = document) => r.querySelector(s);

// ------------------------------------------------------------ seret isyarat (drag & drop)
function soalSeret(q) {
  const kotak = q.huruf.map((_, i) => {
    const k = q.isi[i];
    return `<div class="slot ${k ? "terisi" : ""}" data-slot="${i}">${k ? `<img src="${A.foto(k.h)}" alt="Isyarat ${k.h}" draggable="false">` : `<span>${i + 1}</span>`}</div>`;
  }).join("");
  const dipakai = new Set(q.isi.filter(Boolean).map((k) => k.i));
  const kepingan = q.kepingan.map((k) => dipakai.has(k.i) ? `<div class="keping kosong"></div>`
    : `<button type="button" class="keping" data-k="${k.i}" aria-label="Gambar tangan"><img src="${A.foto(k.h)}" alt="" draggable="false"></button>`).join("");
  return `<div class="stim">${foto(q.foto, "foto-soal")}</div>
    <div class="slot-baris">${kotak}</div>
    <div class="panah-soal naik" aria-hidden="true">▲</div>
    <div class="keping-wadah">${kepingan}</div>
    ${q.isi.some(Boolean) && sesi.jawab == null ? '<button type="button" class="btn lebar" id="ulang-seret" aria-label="Kosongkan" style="margin-top:8px">↺</button>' : ""}`;
}

function taruh(q, ki, slot) {
  const keping = q.kepingan.find((k) => k.i === ki);
  if (!keping) return;
  if (slot == null) slot = q.huruf.findIndex((_, i) => !q.isi[i]);
  if (slot < 0) return;
  q.isi[slot] = keping;
  bunyiKeping(q.isi.filter(Boolean).length - 1);
  getar(15);
  if (q.huruf.every((_, i) => q.isi[i])) jawab(q.isi.map((k) => k.h).join(""));
  else tampilSoal();
}

function pasangSeret(q) {
  const ul = el.querySelector("#ulang-seret");
  if (ul) ul.onclick = () => { q.isi = []; tampilSoal(); };
  el.querySelectorAll(".slot.terisi").forEach((s) => { s.onclick = () => { q.isi[Number(s.dataset.slot)] = undefined; tampilSoal(); }; });
  el.querySelectorAll("button.keping").forEach((b) => {
    const ki = Number(b.dataset.k);
    let seret = null;
    b.addEventListener("pointerdown", (e) => {
      e.preventDefault();
      bunyiAmbil();
      const r = b.getBoundingClientRect();
      const bayang = b.cloneNode(true);
      bayang.querySelectorAll(".tunjuk").forEach((x) => x.remove());
      bayang.classList.add("melayang");
      bayang.style.width = `${r.width}px`;
      bayang.style.height = `${r.height}px`;
      document.body.appendChild(bayang);
      seret = { bayang, dx: e.clientX - r.left, dy: e.clientY - r.top, x0: e.clientX, y0: e.clientY, gerak: false };
      const pindah = (ev) => {
        seret.gerak = seret.gerak || Math.hypot(ev.clientX - seret.x0, ev.clientY - seret.y0) > 6;
        bayang.style.transform = `translate(${ev.clientX - seret.dx}px, ${ev.clientY - seret.dy}px)`;
        el.querySelectorAll(".slot").forEach((s) => s.classList.remove("sasaran"));
        const s = slotDi(ev.clientX, ev.clientY);
        if (s) s.classList.add("sasaran");
      };
      const lepas = (ev) => {
        window.removeEventListener("pointermove", pindah);
        window.removeEventListener("pointerup", lepas);
        window.removeEventListener("pointercancel", lepas);
        bayang.remove();
        if (!seret.gerak) return taruh(q, ki, null); // ketuk = isi kotak kosong berikutnya
        const s = slotDi(ev.clientX, ev.clientY);
        if (s) taruh(q, ki, Number(s.dataset.slot));
        else el.querySelectorAll(".slot").forEach((x) => x.classList.remove("sasaran"));
      };
      pindah(e);
      window.addEventListener("pointermove", pindah);
      window.addEventListener("pointerup", lepas);
      window.addEventListener("pointercancel", lepas);
    });
  });
}
function slotDi(x, y) {
  return [...el.querySelectorAll(".slot")].find((s) => {
    const r = s.getBoundingClientRect();
    return x >= r.left - 8 && x <= r.right + 8 && y >= r.top - 8 && y <= r.bottom + 8;
  }) || null;
}

// ------------------------------------------------------------ jawaban yang benar
// Ringkasan satu soal (umpan balik & ulasan): gambar + jawaban + isyarat + teks untuk suara.
function ulasSoal(q) {
  const info = A.K.hurufMap[q.benar];
  if (q.jenis === "tangan" || q.jenis === "pilihTangan") {
    return { gambar: `<img class="ulas-foto" src="${A.foto(q.benar)}" alt="">`, html: A.esc(q.benar), teks: q.benar, isyarat: "", dengar: (info && info.suara) || q.benar };
  }
  if (q.jenis === "awal") {
    return { gambar: foto(q.foto, "ulas-foto"), html: `<span class="eja-kata">${bulatAwal(q.kata.toUpperCase())}</span>`, teks: q.kata, isyarat: `<span class="ulas-tangan">${tangan(q.benar)}</span>`, dengar: q.kata };
  }
  if (q.kalimat) return { gambar: foto(q.foto, "ulas-foto"), html: A.esc(q.kalimat), teks: q.kalimat, isyarat: "", dengar: q.kalimat };
  return { gambar: foto(q.foto, "ulas-foto"), html: A.esc(q.kata.toUpperCase()), teks: q.kata.toUpperCase(), isyarat: A.strip(q.kata, 34, false), dengar: q.kata };
}

// ------------------------------------------------------------ layar: skor akhir
function selesai() {
  const { L, soal, benar, riwayat, latihan, maksBeruntun } = sesi;
  const skor = Math.round((benar / soal.length) * 100);
  const salah = riwayat.filter((r) => !r.ok);
  let baru = [], rekor = false, info = "";
  if (!latihan) {
    const p = progres();
    const sebelum = LEVEL.filter((x) => terbuka(x, p)).map((x) => x.id);
    const pr = p[L.id];
    rekor = pr.main > 0 && skor > pr.terbaik;
    pr.main += 1;
    if (skor >= LULUS) pr.lulus += 1;
    pr.terbaik = Math.max(pr.terbaik, skor);
    A.simpan.taruh("kuisProgres", p);
    baru = LEVEL.filter((x) => terbuka(x, p) && !sebelum.includes(x.id));
    // kemajuan menuju level yang masih terkunci karena level ini
    const berikut = LEVEL.find((x) => x.syarat && x.syarat.level === L.id && !terbuka(x, p));
    if (berikut) {
      const n = pr.lulus, perlu = berikut.syarat.kali;
      info = `<div class="menuju"><span>🔒 <img src="${berikut.foto}" alt=""> ${berikut.judul}: ${n}/${perlu}</span>
        <div class="kemajuan"><i style="width:${(n / perlu) * 100}%"></i></div></div>`;
    }
  }

  const b = bintang(skor);
  // maskot ikut bereaksi: berdua bersorak bila lulus, satu menyemangati bila belum
  const pesan = skor === 100 ? ["duo-semangat", "Sempurna!"] : skor >= 90 ? ["duo-semangat", "Luar biasa!"]
    : skor >= LULUS ? ["duo-semangat", "Hebat!"] : skor >= 50 ? ["lebah-poni", "Sedikit lagi!"] : ["lebah-kuncir", "Ayo coba lagi!"];
  const anim = skor >= 90 ? "rayakan" : skor >= LULUS ? "lompat" : skor >= 50 ? "angguk" : "goyang";
  const kartuBaru = baru.map((x) => `<div class="naik-level">
      <div class="nl-lencana" aria-hidden="true"><img src="${x.foto}" alt=""></div>
      <div><b>NAIK LEVEL!</b><span>${x.judul}</span></div>
      <button type="button" class="btn utama" data-main="${x.id}" aria-label="Main ${x.judul}">▶</button>
    </div>`).join("");
  const ulas = salah.length ? `<details class="ulas" ${salah.length <= 5 ? "open" : ""}>
      <summary>📝 ${salah.length} ✖</summary>
      ${salah.map(({ q }, i) => { const u = ulasSoal(q); return `<div class="ulas-baris">
        <span class="ulas-gbr">${u.gambar}</span>
        <div class="ulas-isi"><b>${u.html}</b>${u.isyarat}</div>
        <button type="button" class="btn kecil-btn" data-dengar="${i}" aria-label="Dengarkan">🔊</button></div>`; }).join("")}
    </details>` : `<div class="umpan ok"><span class="tanda">✔</span> 🎉</div>`;

  el.innerHTML = `
    <div class="hasil ${anim}">
      <div class="hasil-ikon" aria-hidden="true"><img src="maskot/${pesan[0]}.webp" alt=""></div>
      <h2>${pesan[1]}</h2>
      ${rekor ? '<div class="rekor">🏅 Rekor baru!</div>' : ""}
      <div class="hasil-skor"><b data-skor="${skor}">0</b><span>/100</span></div>
      <div class="hasil-bintang" aria-label="${b} dari 3 bintang">${[0, 1, 2].map((i) => `<span class="${i < b ? "nyala" : ""}" style="animation-delay:${0.6 + i * 0.25}s">★</span>`).join("")}</div>
      <p>✔ ${benar} / ${soal.length}${latihan ? " · latihan" : ""}${maksBeruntun >= 3 ? ` · 🔥 ${maksBeruntun}` : ""}</p>
      ${kartuBaru}${info}${ulas}
      ${salah.length ? '<button type="button" class="btn lebar" id="latih">🎯 Latih yang salah</button>' : ""}
      <button type="button" class="btn utama lebar" id="lagi" style="margin-top:8px">↻ Main lagi</button>
      <button type="button" class="btn lebar" id="ke-menu" style="margin-top:8px">☰ Pilih level</button>
    </div>`;
  // angka skor naik pelan-pelan
  const angka = el.querySelector("[data-skor]");
  const mulai = performance.now();
  const naik = (now) => { const f = Math.min(1, (now - mulai) / 700); angka.textContent = Math.round(skor * f); if (f < 1) requestAnimationFrame(naik); };
  requestAnimationFrame(naik);
  setTimeout(() => { angka.textContent = skor; }, 900);

  bunyiSelesai(skor);
  // bintang berbunyi "ting" satu per satu saat muncul, lalu suara pemandu
  for (let i = 0; i < b; i++) setTimeout(() => nada([[1175 + i * 220, 0.18]], "sine"), 600 + i * 250);
  setTimeout(() => {
    if (!el.querySelector(".hasil")) return;
    const j = skor === 100 ? "sempurna" : skor >= LULUS ? "lulus" : skor >= 50 ? "hampir" : "coba";
    if (baru.length) pemandu(j, acak1(A.K.suaraKuis.naik)); else pemandu(j);
  }, 1500);
  if (baru.length) setTimeout(() => { nada([[784, 0.12], [988, 0.12], [1175, 0.12], [1568, 0.4]]); getar([80, 50, 80, 50, 300]); }, 1200);
  if (skor >= 90 || baru.length) hujan(["🎉", "⭐", "🎈", "✨", "🌟", "🏆"], 32);
  else if (skor >= LULUS) hujan(["⭐", "✨", "🌟"], 18);
  else if (skor >= 50) hujan(["👍", "✨"], 8);
  el.querySelector("#lagi").onclick = () => mulaiSesi(L.id);
  el.querySelector("#ke-menu").onclick = () => { diam(); menu(); };
  const latih = el.querySelector("#latih");
  if (latih) latih.onclick = () => latihSalah(salah);
  el.querySelectorAll("[data-main]").forEach((x) => { x.onclick = () => mulaiSesi(x.dataset.main); });
  el.querySelectorAll("[data-dengar]").forEach((x) => { x.onclick = () => A.ucapkan(ulasSoal(salah[Number(x.dataset.dengar)].q).dengar); });
  window.scrollTo(0, 0);
}

// ------------------------------------------------------------ pintu masuk
export function tampilkan(wadah, alat) {
  A = alat;
  el = wadah;
  if (sesi) tampilSoal(); else menu();
  return () => { /* sesi disimpan di memori agar bisa dilanjut saat kembali ke tab Kuis */ };
}
