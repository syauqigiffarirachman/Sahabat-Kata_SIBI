// Kuis bertingkat (masukan guru SLB):
// - jumlah soal dibatasi per sesi dan diacak setiap kali main, tanpa soal kembar;
// - semua soal diambil dari kamus (kosakata + kalimat), opsi jawaban satu kategori
//   dengan jawabannya agar tetap sesuai konteks;
// - selesai sesi: skor, bintang, animasi sesuai skor, bunyi, dan getar;
// - level: Huruf -> Kata -> Seret isyarat -> Kalimat (dibuka setelah lulus level sebelumnya).
import { gbr } from "./gambar.js";

export const LULUS = 70; // skor minimal untuk "lulus" satu sesi

// syarat buka: { level, kali } = lulus level itu sebanyak `kali` sesi
const LEVEL = [
  { id: "huruf", judul: "Kuis Huruf", ikon: "🔤", soal: 10, ket: "Tebak huruf, pilih tangan, dan huruf awal benda." },
  { id: "kata", judul: "Kuis Kata", ikon: "🖼️", soal: 15, ket: "Cocokkan isyarat, gambar, dan tulisan kata.", syarat: { level: "huruf", kali: 1 } },
  { id: "seret", judul: "Seret Isyarat", ikon: "✋", soal: 8, ket: "Seret gambar tangan SIBI sesuai gambar.", syarat: { level: "kata", kali: 1 } },
  { id: "kalimat", judul: "Kuis Kalimat", ikon: "💬", soal: 10, ket: "Lengkapi, susun, dan cocokkan kalimat dengan gambar.", syarat: { level: "kata", kali: 3 } },
];

const acak = (a) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const pecah = (k) => k.replace(/[.,?!]/g, "").split(/\s+/).filter(Boolean);
const bintang = (skor) => (skor >= 90 ? 3 : skor >= LULUS ? 2 : skor >= 50 ? 1 : 0);

let A = null;   // alat dari app.js
let el = null;  // wadah halaman
let sesi = null;

// ------------------------------------------------------------ progres (disimpan)
function progres() {
  const p = A.simpan.ambil("kuisProgres", {});
  for (const L of LEVEL) p[L.id] = Object.assign({ main: 0, lulus: 0, terbaik: 0 }, p[L.id]);
  return p;
}
function terbuka(L, p) {
  return !L.syarat || p[L.syarat.level].lulus >= L.syarat.kali;
}

// ------------------------------------------------------------ bank soal (semua dari kamus)
function bankKata() {
  // kata bergambar konkret (bukan kata bantu/sapaan yang maknanya abstrak), satu kata,
  // 3-8 huruf: enak dieja di layar HP
  return A.K.kosakata.filter(([k, , kat]) => kat !== A.K.kataBantu && kat !== "Sapaan" && /^[A-Za-z]{3,8}$/.test(k));
}
function sekategori(item, bank, n) {
  const [k, , kat] = item;
  let lain = acak(bank.filter((x) => x[2] === kat && x[0] !== k));
  if (lain.length < n) lain = lain.concat(acak(bank.filter((x) => x[2] !== kat && x[0] !== k)));
  return lain.slice(0, n);
}

// Urutan jenis soal satu sesi: semua jenis muncul bergiliran, urutannya diacak.
function giliran(jenis, n) {
  const out = [];
  while (out.length < n) out.push(...acak(jenis));
  return out.slice(0, n);
}

function buatSoal(id, n) {
  if (id === "huruf") {
    // 3 jenis: tangan -> huruf, huruf -> tangan, gambar benda -> huruf awal (nyambung ke fitur Eja)
    const semua = A.K.huruf.map((x) => x.h);
    const urut = giliran(["huruf", "tangan", "awal"], n);
    return acak(semua).slice(0, n).map((h, i) => {
      const pilihan = acak([h, ...acak(semua.filter((x) => x !== h)).slice(0, 3)]);
      const contoh = (A.K.contoh[h] || [])[0];
      if (urut[i] === "awal" && contoh) return { jenis: "awal", benar: h, contoh, pilihan };
      return { jenis: urut[i] === "awal" ? "huruf" : urut[i], benar: h, pilihan };
    });
  }
  if (id === "kata") {
    // 3 jenis: isyarat -> gambar, gambar -> isyarat, tulisan -> gambar (paham makna kata)
    const bank = bankKata();
    const urut = giliran(["isyarat", "gambar", "baca"], n);
    return acak(bank).slice(0, n).map((item, i) => ({
      jenis: urut[i], item, benar: item[0], pilihan: acak([item, ...sekategori(item, bank, 3)]),
    }));
  }
  if (id === "seret") {
    const bank = bankKata().filter(([k]) => k.length <= 5);
    return acak(bank).slice(0, n).map((item) => {
      const huruf = [...item[0].toUpperCase()];
      const pengecoh = acak(A.K.huruf.map((x) => x.h).filter((h) => !huruf.includes(h))).slice(0, 2);
      return { jenis: "seret", item, benar: item[0], huruf, kepingan: acak([...huruf, ...pengecoh].map((h, i) => ({ h, i }))), isi: [] };
    });
  }
  // kalimat: 3 jenis: lengkapi, susun, gambar situasi -> pilih kalimat yang cocok
  const kamus = new Map(A.K.kosakata.map((x) => [A.kunci(x[0]), x]));
  const bank = A.K.kosakata.filter(([k]) => /^[A-Za-z]{2,8}$/.test(k));
  const urut = giliran(["lengkapi", "susun", "cocok"], n);
  return acak(A.K.kalimat).slice(0, n).map(([kalimat, g], i) => {
    const kata = pecah(kalimat);
    if (urut[i] === "lengkapi") {
      // kata yang dihilangkan: kata bermakna (bukan kata bantu) bila ada
      const calon = kata.map((t, j) => j).filter((j) => { const x = kamus.get(A.kunci(kata[j])); return x && x[2] !== A.K.kataBantu; });
      const j = calon.length ? calon[Math.floor(Math.random() * calon.length)] : kata.length - 1;
      const item = kamus.get(A.kunci(kata[j])) || [kata[j], "", ""];
      // opsi ditulis dengan huruf besar/kecil yang sama dengan jawabannya (agar tidak jadi petunjuk)
      const kecil = kata[j] === kata[j].toLowerCase();
      const lain = sekategori(item, bank.filter((x) => !kata.some((t) => A.kunci(t) === A.kunci(x[0]))), 3)
        .map((x) => (kecil ? x[0].toLowerCase() : x[0]));
      return { jenis: "lengkapi", kalimat, g, kata, j, benar: kata[j], pilihan: acak([kata[j], ...lain]) };
    }
    if (urut[i] === "cocok") {
      // pengecoh: kalimat lain bergambar beda, utamakan yang awalnya sama ("Saya ...") agar anak
      // harus memahami isi kalimat, bukan sekadar kata pertama
      const lain = A.K.kalimat.filter(([k, gg]) => k !== kalimat && gg !== g);
      const mirip = acak(lain.filter(([k]) => pecah(k)[0] === kata[0]));
      const pengecoh = [...mirip, ...acak(lain.filter((x) => !mirip.includes(x)))].slice(0, 2).map((x) => x[0]);
      return { jenis: "cocok", kalimat, g, kata, benar: kalimat, pilihan: acak([kalimat, ...pengecoh]) };
    }
    let urutan = kata.map((_, j) => j), ac = acak(urutan);
    while (kata.length > 1 && ac.join() === urutan.join()) ac = acak(urutan);
    return { jenis: "susun", kalimat, g, kata, acak: ac, susun: [], benar: kata.join(" ") };
  });
}

// ------------------------------------------------------------ bunyi & getar (tanpa file)
let ctx = null;
function nada(urutan, tipe = "triangle") {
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
const getar = (pola) => { try { navigator.vibrate && navigator.vibrate(pola); } catch (e) { /* abaikan */ } };
const bunyiBenar = () => { nada([[660, 0.12], [880, 0.18]]); getar(40); };
const bunyiSalah = () => { nada([[300, 0.18], [220, 0.25]], "sine"); getar([60, 40, 60]); };
function bunyiSelesai(skor) {
  if (skor >= 90) { nada([[523, 0.14], [659, 0.14], [784, 0.14], [1047, 0.4]]); getar([120, 60, 120, 60, 400]); }
  else if (skor >= LULUS) { nada([[523, 0.15], [659, 0.15], [784, 0.35]]); getar([120, 60, 300]); }
  else if (skor >= 50) { nada([[523, 0.2], [587, 0.3]]); getar(250); }
  else { nada([[392, 0.25], [349, 0.25], [392, 0.35]], "sine"); getar([200, 100, 200]); }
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
        <p>Ayo main kuis! Kumpulkan bintang dan buka level baru.</p></div>
      <div class="ringkas"><span>⭐ ${LEVEL.reduce((s, L) => s + bintang(p[L.id].terbaik), 0)} / ${LEVEL.length * 3} bintang</span>
        <span>🔓 Level ${LEVEL.filter((L) => terbuka(L, p)).length} / ${LEVEL.length}</span></div>
      <p class="kecil" style="text-align:center;margin:0 0 6px">Selesaikan level untuk membuka level berikutnya. Lulus = skor ${LULUS} ke atas.</p>
      ${LEVEL.map((L, i) => {
        const pr = p[L.id], buka = terbuka(L, p);
        const syarat = L.syarat ? LEVEL.find((x) => x.id === L.syarat.level) : null;
        const kunciTeks = syarat ? `🔒 Lulus ${syarat.judul} ${L.syarat.kali}× (${Math.min(p[syarat.id].lulus, L.syarat.kali)}/${L.syarat.kali})` : "";
        return `<button type="button" class="level ${buka ? "" : "terkunci"}" data-level="${L.id}" ${buka ? "" : "disabled"}>
          <span class="lv-no">${i + 1}</span>
          <span class="lv-ikon" aria-hidden="true">${buka ? L.ikon : "🔒"}</span>
          <span class="lv-teks"><b>${L.judul}</b><small>${buka ? `${L.soal} soal · ${L.ket}` : kunciTeks}</small></span>
          <span class="lv-bintang" aria-label="${bintang(pr.terbaik)} bintang">${"★".repeat(bintang(pr.terbaik))}${"☆".repeat(3 - bintang(pr.terbaik))}<small>${pr.main ? `terbaik ${pr.terbaik}` : "belum main"}</small></span>
        </button>`;
      }).join("")}
    </div>`;
  el.querySelector(".kuis-menu").addEventListener("click", (e) => {
    const b = e.target.closest("button[data-level]");
    if (b && !b.disabled) mulaiSesi(b.dataset.level);
  });
}

function sesiBaru(L, soal, latihan = false) {
  sesi = { L, soal, no: 0, benar: 0, jawab: null, riwayat: [], beruntun: 0, maksBeruntun: 0, latihan };
  tampilSoal();
  window.scrollTo(0, 0);
}

// Latihan ulang soal yang salah: salinan bersih dari soalnya, tidak dihitung ke level.
function latihSalah(daftar) {
  const soal = acak(daftar.map(({ q }) => ({ ...q, susun: [], isi: [], acak: q.acak && acak(q.acak) })));
  sesiBaru(sesi.L, soal, true);
}

function mulaiSesi(id) {
  const L = LEVEL.find((x) => x.id === id);
  sesiBaru(L, buatSoal(id, L.soal));
  A.simpan.taruh("jenisKuis", id);
}

// ------------------------------------------------------------ layar: soal
function kepala() {
  const { L, no, soal, benar } = sesi;
  return `<div class="sesi-atas">
      <button type="button" class="btn kecil-btn" id="keluar" aria-label="Keluar dari kuis">✕</button>
      <div class="sesi-info"><b>${L.ikon} ${L.judul}${sesi.latihan ? " · latihan" : ""}</b><span>Soal ${no + 1} / ${soal.length} · Benar ${benar}</span></div>
    </div>
    <div class="kemajuan" aria-hidden="true"><i style="width:${(no / soal.length) * 100}%"></i></div>`;
}

// kata dengan huruf pertamanya dibulatkan (sama seperti fitur Eja)
const bulatAwal = (kata) => `<span class="bulat">${A.esc(kata[0])}</span>${A.esc(kata.slice(1))}`;

function tombolOpsi(q, daftar) {
  return daftar.map(([label, nilai]) => {
    let kelas = "btn";
    if (sesi.jawab != null) { if (nilai === q.benar) kelas += " benar"; else if (nilai === sesi.jawab) kelas += " salah"; }
    return `<button type="button" class="${kelas}" data-j="${A.esc(nilai)}" ${sesi.jawab != null ? "disabled" : ""}>${label}</button>`;
  }).join("");
}

function tampilSoal() {
  const q = sesi.soal[sesi.no];
  let badan = "";
  if (q.jenis === "huruf") {
    badan = `<h3 class="tanya">Huruf apa ini?</h3>
      <div class="kotak-tangan soal"><img src="${A.foto(q.benar)}" alt="Tebak bentuk tangan ini" width="300" height="300"></div>
      <div class="pilihan">${tombolOpsi(q, q.pilihan.map((h) => [h, h]))}</div>`;
  } else if (q.jenis === "tangan") {
    badan = `<h3 class="tanya">Mana isyarat tangan huruf ini?</h3>
      <div class="huruf-soal">${q.benar}</div>
      <div class="pilihan foto-opsi">${tombolOpsi(q, q.pilihan.map((h) => [`<img src="${A.foto(h)}" alt="Pilihan isyarat" draggable="false">`, h]))}</div>`;
  } else if (q.jenis === "awal") {
    const kata = sesi.jawab != null ? `<div class="eja-kata">${bulatAwal(q.contoh[0])}</div>` : "";
    badan = `<h3 class="tanya">Benda ini diawali huruf apa?</h3>
      <div class="gambar-soal">${gbr(q.contoh[1], "besar")}</div>${kata}
      <div class="pilihan">${tombolOpsi(q, q.pilihan.map((h) => [h, h]))}</div>`;
  } else if (q.jenis === "baca") {
    badan = `<h3 class="tanya">Gambar mana yang sesuai kata ini?</h3>
      <div class="kata-soal">${A.esc(q.benar)}</div>
      <div class="pilihan gambar-opsi">${tombolOpsi(q, q.pilihan.map(([k, g]) => [gbr(g, "kartu") || "", k]))}</div>`;
  } else if (q.jenis === "cocok") {
    badan = `<h3 class="tanya">Kalimat mana yang sesuai gambar ini?</h3>
      <div class="gambar-soal">${gbr(q.g, "besar")}</div>
      <div class="pilihan kalimat-opsi">${tombolOpsi(q, q.pilihan.map((k) => [A.esc(k), k]))}</div>`;
  } else if (q.jenis === "isyarat") {
    badan = `<h3 class="tanya">Kata apa ini? Baca isyarat hurufnya.</h3>
      ${A.strip(q.benar, 60, false)}
      <div class="pilihan kata">${tombolOpsi(q, q.pilihan.map(([k, g]) => [`<span class="em">${gbr(g, "kecil")}</span>${A.esc(k)}`, k]))}</div>`;
  } else if (q.jenis === "gambar") {
    badan = `<h3 class="tanya">Isyarat mana yang sesuai gambar ini?</h3>
      <div class="gambar-soal">${gbr(q.item[1], "besar")}</div>
      <div class="pilihan isyarat-opsi">${tombolOpsi(q, q.pilihan.map(([k]) => [A.strip(k, 34, false), k]))}</div>`;
  } else if (q.jenis === "seret") {
    badan = soalSeret(q);
  } else if (q.jenis === "lengkapi") {
    const kal = q.kata.map((t, j) => (j === q.j && sesi.jawab == null ? "<u>?</u>" : A.esc(t))).join(" ");
    badan = `<h3 class="tanya">Lengkapi kalimatnya!</h3>
      <div class="soal-kalimat"><span class="em">${gbr(q.g, "kecil")}</span>${kal}</div>
      <p class="kecil" style="text-align:center;margin:0">Isyarat kata yang hilang:</p>
      ${A.strip(q.benar, 52, false)}
      <div class="pilihan kata">${tombolOpsi(q, q.pilihan.map((k) => [A.esc(k), k]))}</div>`;
  } else {
    const tersusun = q.susun.map((j) => q.kata[j]).join(" ");
    badan = `<h3 class="tanya">Susun kalimatnya!</h3>
      <div class="soal-kalimat"><span class="em">${gbr(q.g, "kecil")}</span></div>
      <p class="kecil" style="text-align:center;margin:0">Baca isyarat tiap kata, lalu tekan kata sesuai urutan.</p>
      ${q.kata.map((t) => A.strip(t, 38, false)).join('<div class="pemisah-kata"></div>')}
      <div class="susun">${A.esc(tersusun) || "…"}</div>
      <div class="susun-pilihan">${q.acak.map((j) => `<button type="button" class="btn" data-s="${j}" ${sesi.jawab != null || q.susun.includes(j) ? "disabled" : ""}>${A.esc(q.kata[j])}</button>`).join("")}</div>
      ${q.susun.length && sesi.jawab == null ? '<button type="button" class="btn lebar" id="ulang" style="margin-top:8px">↺ Ulangi susunan</button>' : ""}`;
  }
  el.innerHTML = `${kepala()}${badan}<div id="umpan"></div>`;
  el.querySelector("#keluar").onclick = menu; // keluar: sesi ini tidak dihitung

  el.querySelectorAll("button[data-j]").forEach((b) => { b.onclick = () => jawab(b.dataset.j); });
  el.querySelectorAll("button[data-s]").forEach((b) => {
    b.onclick = () => {
      q.susun.push(Number(b.dataset.s));
      if (q.susun.length === q.kata.length) jawab(q.susun.map((j) => q.kata[j]).join(" "));
      else tampilSoal();
    };
  });
  const ulang = el.querySelector("#ulang");
  if (ulang) ulang.onclick = () => { q.susun = []; tampilSoal(); };
  if (q.jenis === "seret" && sesi.jawab == null) pasangSeret(q);
  if (sesi.jawab != null) umpan(q);
}

function jawab(nilai) {
  if (sesi.jawab != null) return;
  const q = sesi.soal[sesi.no];
  sesi.jawab = nilai;
  const ok = A.kunci(nilai) === A.kunci(q.benar) && nilai.split(" ").length === q.benar.split(" ").length;
  sesi.ok = q.jenis === "susun" ? nilai === q.benar : ok;
  sesi.riwayat.push({ q, ok: sesi.ok });
  if (sesi.ok) {
    sesi.benar += 1;
    sesi.beruntun += 1;
    sesi.maksBeruntun = Math.max(sesi.maksBeruntun, sesi.beruntun);
    if (sesi.beruntun >= 3) { nada([[660, 0.1], [880, 0.1], [1175, 0.22]]); getar([40, 40, 80]); } else bunyiBenar();
  } else { sesi.beruntun = 0; bunyiSalah(); }
  if (q.jenis === "awal") A.ucapkan(q.contoh[0]);
  else if (["huruf", "tangan"].includes(q.jenis)) { const info = A.K.hurufMap[q.benar]; A.ucapkan(info.suara || q.benar); }
  else if (q.kalimat) A.ucapkan(q.kalimat);
  else A.ucapkan(q.benar);
  tampilSoal();
}

function umpan(q) {
  const ok = sesi.ok;
  const jawaban = q.jenis === "awal" ? `huruf ${q.benar} (${gbr(q.contoh[1], "mini")} ${A.esc(q.contoh[0])})`
    : ["huruf", "tangan"].includes(q.jenis) ? `huruf ${q.benar}`
    : q.item ? `${gbr(q.item[1], "mini")} ${A.esc(q.benar)}` : `“${A.esc(q.kalimat)}”`;
  const api = ok && sesi.beruntun >= 3 ? `<div class="beruntun">🔥 ${sesi.beruntun} benar beruntun!</div>` : "";
  const terakhir = sesi.no === sesi.soal.length - 1;
  $("#umpan", el).innerHTML = `<div class="umpan ${ok ? "ok" : "no"}">${ok ? `Hebat! Jawabannya ${jawaban} 🎉` : `Belum tepat. Jawabannya ${jawaban}`}</div>${api}
    <button type="button" class="btn utama lebar" id="lanjut" style="margin-top:10px">${terakhir ? "Lihat skor 🏁" : "Soal berikutnya ▶"}</button>`;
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
  return `<h3 class="tanya">Seret gambar tangan SIBI sesuai gambar ini!</h3>
    <div class="gambar-soal">${gbr(q.item[1], "besar")}</div>
    <p class="kecil" style="text-align:center;margin:0">${q.huruf.length} huruf. Seret (atau ketuk) tangan ke kotak secara berurutan.</p>
    <div class="slot-baris">${kotak}</div>
    <div class="keping-wadah">${kepingan}</div>
    ${q.isi.some(Boolean) && sesi.jawab == null ? '<button type="button" class="btn lebar" id="ulang-seret" style="margin-top:8px">↺ Kosongkan</button>' : ""}`;
}

function taruh(q, ki, slot) {
  const keping = q.kepingan.find((k) => k.i === ki);
  if (!keping) return;
  if (slot == null) slot = q.huruf.findIndex((_, i) => !q.isi[i]);
  if (slot < 0) return;
  q.isi[slot] = keping;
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
      const r = b.getBoundingClientRect();
      const bayang = b.cloneNode(true);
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

// ------------------------------------------------------------ layar: skor akhir
// Ringkasan satu soal untuk ulasan: gambar/isyarat + jawaban yang benar.
function ulasSoal(q) {
  if (["huruf", "tangan"].includes(q.jenis)) return { gambar: `<img class="ulas-foto" src="${A.foto(q.benar)}" alt="">`, teks: `Huruf ${q.benar}`, isyarat: "", dengar: A.K.hurufMap[q.benar].suara || q.benar };
  if (q.jenis === "awal") return { gambar: gbr(q.contoh[1], "kecil"), teks: `${q.contoh[0]} → huruf ${q.benar}`, isyarat: A.strip(q.benar, 34, false), dengar: q.contoh[0] };
  if (q.item) return { gambar: gbr(q.item[1], "kecil"), teks: q.benar, isyarat: A.strip(q.benar, 34, false), dengar: q.benar };
  return { gambar: gbr(q.g, "kecil"), teks: q.kalimat, isyarat: "", dengar: q.kalimat };
}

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
      info = `<div class="menuju"><span>🔒 ${berikut.judul}: lulus ${L.judul} ${n}/${perlu}</span>
        <div class="kemajuan"><i style="width:${(n / perlu) * 100}%"></i></div>
        <small>${skor >= LULUS ? `Tinggal ${perlu - n}× lagi!` : `Dapatkan skor ${LULUS}+ untuk menambah.`}</small></div>`;
    }
  }

  const b = bintang(skor);
  // maskot ikut bereaksi: berdua bersorak bila lulus, satu menyemangati bila belum
  const pesan = skor === 100 ? ["duo-semangat", "Sempurna! Semua benar!"] : skor >= 90 ? ["duo-semangat", "Luar biasa!"]
    : skor >= LULUS ? ["duo-semangat", "Hebat, kamu lulus!"] : skor >= 50 ? ["lebah-poni", "Bagus! Sedikit lagi lulus."] : ["lebah-kuncir", "Ayo coba lagi, pasti bisa!"];
  const anim = skor >= 90 ? "rayakan" : skor >= LULUS ? "lompat" : skor >= 50 ? "angguk" : "goyang";
  const kartuBaru = baru.map((x) => `<div class="naik-level">
      <div class="nl-lencana" aria-hidden="true">${x.ikon}</div>
      <div><b>NAIK LEVEL!</b><span>${x.judul} sekarang terbuka</span></div>
      <button type="button" class="btn utama" data-main="${x.id}">Main ▶</button>
    </div>`).join("");
  const ulas = salah.length ? `<details class="ulas" ${salah.length <= 5 ? "open" : ""}>
      <summary>📝 Ayo pelajari lagi (${salah.length} soal belum tepat)</summary>
      ${salah.map(({ q }, i) => { const u = ulasSoal(q); return `<div class="ulas-baris">
        <span class="ulas-gbr">${u.gambar}</span>
        <div class="ulas-isi"><b>${A.esc(u.teks)}</b>${u.isyarat}</div>
        <button type="button" class="btn kecil-btn" data-dengar="${i}" aria-label="Dengarkan">🔊</button></div>`; }).join("")}
    </details>` : `<div class="umpan ok">Tidak ada yang salah. Hebat sekali! 🎉</div>`;

  el.innerHTML = `
    <div class="hasil ${anim}">
      <div class="hasil-ikon" aria-hidden="true"><img src="maskot/${pesan[0]}.webp" alt=""></div>
      <h2>${pesan[1]}</h2>
      ${rekor ? '<div class="rekor">🏅 Rekor baru!</div>' : ""}
      <div class="hasil-skor"><b data-skor="${skor}">0</b><span>/100</span></div>
      <div class="hasil-bintang" aria-label="${b} dari 3 bintang">${[0, 1, 2].map((i) => `<span class="${i < b ? "nyala" : ""}" style="animation-delay:${0.6 + i * 0.25}s">★</span>`).join("")}</div>
      <p>${benar} dari ${soal.length} soal benar · ${L.judul}${latihan ? " (latihan)" : ""}${maksBeruntun >= 3 ? ` · 🔥 ${maksBeruntun} beruntun` : ""}</p>
      ${kartuBaru}${info}${ulas}
      ${salah.length ? '<button type="button" class="btn lebar" id="latih">🎯 Latih soal yang salah</button>' : ""}
      <button type="button" class="btn utama lebar" id="lagi" style="margin-top:8px">↻ Main lagi (soal baru)</button>
      <button type="button" class="btn lebar" id="ke-menu" style="margin-top:8px">Pilih level</button>
    </div>`;
  // angka skor naik pelan-pelan
  const angka = el.querySelector("[data-skor]");
  const mulai = performance.now();
  const naik = (now) => { const f = Math.min(1, (now - mulai) / 700); angka.textContent = Math.round(skor * f); if (f < 1) requestAnimationFrame(naik); };
  requestAnimationFrame(naik);
  setTimeout(() => { angka.textContent = skor; }, 900);

  bunyiSelesai(skor);
  if (baru.length) setTimeout(() => { nada([[784, 0.12], [988, 0.12], [1175, 0.12], [1568, 0.4]]); getar([80, 50, 80, 50, 300]); }, 1200);
  if (skor >= 90 || baru.length) hujan(["🎉", "⭐", "🎈", "✨", "🌟", "🏆"], 32);
  else if (skor >= LULUS) hujan(["⭐", "✨", "🌟"], 18);
  else if (skor >= 50) hujan(["👍", "✨"], 8);
  el.querySelector("#lagi").onclick = () => mulaiSesi(L.id);
  el.querySelector("#ke-menu").onclick = menu;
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
