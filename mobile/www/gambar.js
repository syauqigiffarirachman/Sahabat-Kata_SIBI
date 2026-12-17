// Gambar kata: emoji, atau "img:<nama>" = gambar situasi di gambar/<nama>.webp
// (dipakai bila tidak ada emoji yang pas dengan makna kata, mis. lapar, perut).

export const adaGambar = (g) => typeof g === "string" && g.startsWith("img:");

/** HTML gambar kata. `kelas` menentukan ukuran (lihat .gbr di app.css). */
export function gbr(g, kelas = "") {
  if (adaGambar(g)) return `<img class="gbr ${kelas}" src="gambar/${g.slice(4)}.webp" alt="" draggable="false" loading="lazy" decoding="async">`;
  return g || "";
}

/** Untuk teks biasa (label tombol): emoji saja, gambar file dilewati. */
export const gbrTeks = (g) => (adaGambar(g) ? "" : g || "");
