"""Konten belajar SIBI: huruf, deskripsi bentuk tangan, dan contoh kata.

Acuan benar/salah bentuk tangan: Kamus SIBI resmi (https://pkplk.kemendikdasmen.go.id/sibi/).
Huruf G, J, T, Z disesuaikan dengan kamus tersebut atas masukan guru SLB.
"""

HURUF = {
    'A': {"deskripsi": 'Kepalkan seluruh jari dengan ibu jari berdiri tegak merapat di samping jari telunjuk.', "tips": 'Pastikan ibu jari tidak menutupi keempat jari lain.'},
    'B': {"deskripsi": 'Buka keempat jari lurus ke atas rapat, tekuk ibu jari melintang di depan telapak tangan.', "tips": 'Keempat jari harus tegak lurus ke atas.'},
    'C': {"deskripsi": "Lengkungkan seluruh jari dan ibu jari membentuk huruf 'C'.", "tips": 'Hadapkan bukaan lengkungan ke arah samping.'},
    'D': {"deskripsi": 'Tegakkan jari telunjuk ke atas lurus, pertemukan ujung ibu jari dengan ujung jari tengah membentuk lingkaran.', "tips": 'Hanya jari telunjuk yang berdiri lurus.'},
    'E': {"deskripsi": 'Tekuk keempat jari ke arah telapak dengan ujung kuku menempel pada bantalan telapak, ibu jari ditekuk di bawahnya.', "tips": 'Jari tampak seperti cakar melipat.'},
    'F': {"deskripsi": 'Pertemukan ujung jari telunjuk dengan ujung ibu jari membentuk lingkaran, tiga jari lainnya tegak lurus ke atas membuka.', "tips": 'Mirip tanda OK internasional.'},
    'G': {"deskripsi": 'Rentangkan jari telunjuk dan ibu jari lurus mendatar ke samping, sejajar dengan sedikit celah di antaranya. Jari lainnya menekuk.', "tips": 'Seperti menunjukkan benda yang tipis atau kecil.'},
    'H': {"deskripsi": 'Arahkan jari telunjuk dan jari tengah mendatar horizontal ke samping, ibu jari menahan jari manis dan kelingking.', "tips": 'Dua jari mendatar ke samping.'},
    'I': {"deskripsi": 'Tegakkan jari kelingking lurus ke atas, kepalkan keempat jari lainnya dengan ibu jari menindih telunjuk.', "tips": 'Hanya kelingking yang tegak.'},
    'J': {"deskripsi": "Bentuk huruf 'I' (kelingking tegak, jari lain mengepal), lalu ayunkan kelingking melengkung ke samping seperti arah panah.", "tips": "Huruf bergerak: mulai dari 'I', lalu ayun melengkung."},
    'K': {"deskripsi": 'Tegakkan jari telunjuk dan jari tengah ke atas membuka huruf V, selipkan ujung ibu jari di antara pangkal keduanya.', "tips": "Mirip tanda 'Victory' dengan ibu jari di sela jari."},
    'L': {"deskripsi": 'Buka ibu jari dan jari telunjuk membentuk sudut siku-siku 90 derajat (huruf L), lipat jari lainnya.', "tips": 'Bentuk sudut L yang jelas tegak lurus.'},
    'M': {"deskripsi": 'Selipkan ibu jari di bawah tiga jari pertama (telunjuk, tengah, manis) yang melipat ke bawah.', "tips": 'Ibu jari muncul di antara jari manis dan kelingking.'},
    'N': {"deskripsi": 'Selipkan ibu jari di bawah dua jari pertama (telunjuk dan tengah) yang melipat ke bawah.', "tips": 'Mirip M tapi hanya melewati 2 jari.'},
    'O': {"deskripsi": "Pertemukan seluruh ujung jari dengan ujung ibu jari sehingga membentuk bulatan oval 'O'.", "tips": 'Pastikan lubang lingkaran terlihat dari depan.'},
    'P': {"deskripsi": "Bentuk huruf 'K' namun arahkan pergelangan tangan dan kedua jari menunduk ke arah bawah.", "tips": 'Posisi K yang dibalik mengarah ke bawah.'},
    'Q': {"deskripsi": "Bentuk huruf 'G' namun arahkan ujung jari telunjuk dan ibu jari ke bawah diagonal.", "tips": 'Posisi G yang mengarah ke lantai.'},
    'R': {"deskripsi": 'Silangkan jari tengah di belakang jari telunjuk yang keduanya berdiri tegak lurus.', "tips": "Posisi jari menyilang seperti gesture 'fingers crossed'."},
    'S': {"deskripsi": 'Kepalkan seluruh jari dengan ibu jari melintang di depan jari-jari lainnya.', "tips": 'Ibu jari berada di depan telunjuk, tengah, dan manis.'},
    'T': {"deskripsi": 'Hadapkan telapak ke samping. Tegakkan ibu jari, lalu tekuk jari telunjuk sehingga ujungnya menutup ujung ibu jari. Jari lainnya rapat di belakang.', "tips": "Ibu jari menjadi tiang huruf 'T', telunjuk menjadi garis atasnya."},
    'U': {"deskripsi": 'Tegakkan jari telunjuk dan jari tengah lurus ke atas rapat tanpa celah, lipat jari lainnya.', "tips": 'Dua jari tegak merapat rapat.'},
    'V': {"deskripsi": 'Tegakkan jari telunjuk dan jari tengah lurus ke atas membuka membentuk huruf V.', "tips": 'Kedua jari terbuka lebar membentuk huruf V.'},
    'W': {"deskripsi": "Tegakkan jari telunjuk, jari tengah, dan jari manis lurus ke atas membuka huruf 'W'.", "tips": 'Tiga jari tegak seperti garpu.'},
    'X': {"deskripsi": 'Tegakkan jari telunjuk lalu tekuk ruas atasnya membentuk pengait/kait.', "tips": 'Jari telunjuk melengkung seperti kait pancing.'},
    'Y': {"deskripsi": 'Rentangkan ibu jari dan kelingking lebar ke samping, kepalkan tiga jari tengah.', "tips": "Gesture 'Hang Loose' / telepon."},
    'Z': {"deskripsi": "Tegakkan jari telunjuk, jari lain mengepal dengan ibu jari menahan jari tengah. Gerakkan telunjuk menggambar huruf 'Z' di udara.", "tips": 'Huruf bergerak: ke kanan, serong ke kiri bawah, lalu ke kanan lagi.'},
}

# Cara mengucapkan nama huruf (ejaan Bahasa Indonesia) dan gerak mulutnya.
# "ucap" dipakai untuk animasi mulut (tiap huruf = satu bentuk mulut di sibi/mulut.js)
# dan suara cadangan browser. "suara" (opsional) = teks untuk suara manusia/neural;
# bila tidak ada, huruf itu sendiri yang dibacakan (B -> "bé").
BUNYI = {
    'A': {"ucap": "a", "mulut": 'Buka mulut lebar ke bawah. Lidah tidur di dasar mulut.'},
    'B': {"ucap": "be", "mulut": 'Rapatkan kedua bibir, lalu buka sambil menarik sudut bibir sedikit ke samping (é).'},
    'C': {"ucap": "ce", "mulut": 'Gigi atas dan bawah hampir bertemu, bibir sedikit maju, lalu buka menjadi “é”.'},
    'D': {"ucap": "de", "mulut": 'Ujung lidah menempel di belakang gigi atas, lalu turun menjadi “é”.'},
    'E': {"ucap": "e", "mulut": 'Buka mulut sedang, sudut bibir ditarik sedikit ke samping.'},
    'F': {"ucap": "ef", "mulut": 'Ucapkan “é”, lalu gigi atas menyentuh bibir bawah dan udara ditiupkan.'},
    'G': {"ucap": "ge", "mulut": 'Pangkal lidah naik menahan udara di belakang, lalu lepas menjadi “é”.'},
    'H': {"ucap": "ha", "mulut": 'Buka mulut dan hembuskan napas, lalu buka lebar menjadi “a”.'},
    'I': {"ucap": "i", "mulut": 'Tarik bibir lebar ke samping seperti tersenyum, gigi hampir rapat.'},
    'J': {"ucap": "je", "mulut": 'Gigi hampir rapat, bibir sedikit maju, lalu buka menjadi “é”.'},
    'K': {"ucap": "ka", "mulut": 'Pangkal lidah menahan udara di belakang, lalu buka lebar menjadi “a”.'},
    'L': {"ucap": "el", "mulut": 'Ucapkan “é”, lalu ujung lidah naik menempel di belakang gigi atas.'},
    'M': {"ucap": "em", "mulut": 'Ucapkan “é”, lalu rapatkan kedua bibir. Suara keluar dari hidung.'},
    'N': {"ucap": "en", "mulut": 'Ucapkan “é”, lalu ujung lidah menempel di belakang gigi atas. Suara keluar dari hidung.'},
    'O': {"ucap": "o", "mulut": 'Bulatkan bibir dan majukan sedikit, mulut terbuka sedang.'},
    'P': {"ucap": "pe", "mulut": 'Rapatkan bibir dan tahan udara, lalu letupkan dan buka menjadi “é”.'},
    'Q': {"ucap": "ki", "suara": "ki", "mulut": 'Pangkal lidah menahan udara, lalu tarik bibir lebar ke samping menjadi “i”.'},
    'R': {"ucap": "er", "mulut": 'Ucapkan “é”, lalu ujung lidah naik dan bergetar.'},
    'S': {"ucap": "es", "mulut": 'Ucapkan “é”, lalu gigi hampir rapat dan udara mendesis keluar.'},
    'T': {"ucap": "te", "suara": "te", "mulut": 'Ujung lidah menempel di belakang gigi atas, lalu lepaskan menjadi “é”.'},
    'U': {"ucap": "u", "mulut": 'Bulatkan bibir kecil dan majukan seperti meniup.'},
    'V': {"ucap": "ve", "suara": "ve", "mulut": 'Gigi atas menyentuh bibir bawah, lalu buka menjadi “é”.'},
    'W': {"ucap": "we", "suara": "we", "mulut": 'Bulatkan bibir kecil, lalu buka melebar menjadi “é”.'},
    'X': {"ucap": "eks", "mulut": 'Ucapkan “é”, tahan dengan pangkal lidah (k), lalu gigi rapat mendesis (s).'},
    'Y': {"ucap": "ye", "suara": "ye", "mulut": 'Tarik bibir ke samping seperti “i”, lalu buka menjadi “é”.'},
    'Z': {"ucap": "zet", "suara": "zet", "mulut": 'Gigi hampir rapat mendesis, buka menjadi “é”, lalu ujung lidah menempel di gigi atas (t).'},
}

# Contoh kata per huruf: (kata, gambar). Gambar = emoji, atau "img:<nama>" untuk gambar
# situasi di static/gambar/<nama>.webp bila tidak ada emoji yang pas.
CONTOH_KATA = {
    'A': [('Ayam', '🐔'), ('Apel', '🍎')],
    'B': [('Bola', '⚽'), ('Buku', '📕')],
    'C': [('Cicak', '🦎'), ('Cokelat', '🍫')],
    'D': [('Domba', '🐑'), ('Daun', '🍃')],
    'E': [('Ember', 'img:ember'), ('Elang', '🦅')],
    'F': [('Foto', '📷'), ('Flamingo', '🦩')],
    'G': [('Gajah', '🐘'), ('Gitar', '🎸')],
    'H': [('Hujan', '🌧️'), ('Harimau', '🐯')],
    'I': [('Ikan', '🐟'), ('Ibu', '👩')],
    'J': [('Jeruk', '🍊'), ('Jam', '⏰')],
    'K': [('Kucing', '🐱'), ('Kuda', '🐴')],
    'L': [('Lampu', '💡'), ('Layang-layang', '🪁')],
    'M': [('Mobil', '🚗'), ('Mata', '👁️')],
    'N': [('Nanas', '🍍'), ('Nasi', '🍚')],
    'O': [('Obat', '💊'), ('Ombak', '🌊')],
    'P': [('Pisang', '🍌'), ('Payung', '☂️')],
    'Q': [('Quran', '📖')],
    'R': [('Roti', '🍞'), ('Rumah', '🏠')],
    'S': [('Sapi', '🐄'), ('Sepatu', '👟')],
    'T': [('Topi', '👒'), ('Tas', '🎒')],
    'U': [('Ular', '🐍'), ('Udang', '🦐')],
    'V': [('Vas', '🏺'), ('Voli', '🏐')],
    'W': [('Wortel', '🥕'), ('Wajan', '🍳')],
    'X': [('Xilofon', 'img:xilofon')],
    'Y': [('Yoyo', '🪀')],
    'Z': [('Zebra', '🦓')],
}

KATA_ISYARAT = {
    'HALO': {"deskripsi": 'Buka telapak tangan tegak di dekat pelipis lalu gerakkan melambai ke arah luar.', "tips": 'Lambaian ramah setinggi dada atau kepala.'},
    'TERIMA KASIH': {"deskripsi": 'Sentuh ujung jari tangan kanan ke dagu/bibir bawah, lalu gerakkan tangan maju ke arah lawan bicara.', "tips": 'Gerakan sopan mengarah ke orang yang diajak bicara.'},
    'SAYA': {"deskripsi": 'Tunjuk ke arah dada diri sendiri dengan jari telunjuk atau telapak tangan terbuka.', "tips": 'Sentuhkan atau dekatkan ke bagian tengah dada.'},
    'MAAF': {"deskripsi": 'Kepalkan tangan kanan lalu putar melingkar searah jarum jam di atas dada kiri.', "tips": 'Ekspresikan penyesalan di wajah secara bersamaan.'},
    # --- kata sehari-hari anak (deskripsi ringkas; cocokkan dengan kamus SIBI / guru SLB)
    'TOLONG': {"deskripsi": 'Kepalkan tangan kanan dengan ibu jari tegak, letakkan di atas telapak tangan kiri yang terbuka, lalu angkat keduanya bersama ke depan.', "tips": 'Wajah memohon membuat maknanya lebih jelas.'},
    'YA': {"deskripsi": 'Kepalkan tangan lalu anggukkan kepalan naik-turun seperti kepala mengangguk.', "tips": 'Bisa sambil mengangguk.'},
    'TIDAK': {"deskripsi": 'Tegakkan jari telunjuk lalu goyangkan ke kiri dan ke kanan.', "tips": 'Sambil menggeleng pelan.'},
    'MAKAN': {"deskripsi": 'Kuncupkan ujung semua jari bertemu ibu jari, lalu dekatkan ke mulut beberapa kali.', "tips": 'Seperti menyuapkan makanan ke mulut.'},
    'MINUM': {"deskripsi": 'Bentuk tangan seperti memegang gelas (huruf C), lalu dekatkan ke mulut dan miringkan.', "tips": 'Seperti meneguk minuman dari gelas.'},
    'TIDUR': {"deskripsi": 'Rapatkan telapak tangan di samping pipi lalu miringkan kepala dan pejamkan mata.', "tips": 'Seperti meletakkan kepala di atas bantal.'},
    'MANDI': {"deskripsi": 'Kepalkan kedua tangan lalu gosokkan naik-turun di depan dada.', "tips": 'Seperti menggosok badan dengan sabun.'},
    'MAIN': {"deskripsi": 'Bentuk huruf Y dengan kedua tangan (ibu jari dan kelingking terbuka), lalu goyangkan memutar di depan badan.', "tips": 'Gerakan riang dan santai.'},
    'BELAJAR': {"deskripsi": 'Ambil "isi" dari telapak tangan kiri dengan jari-jari tangan kanan, lalu kuncupkan dan bawa ke dahi.', "tips": 'Seperti memasukkan ilmu dari buku ke kepala.'},
    'IBU': {"deskripsi": 'Buka telapak tangan dengan jari terbuka, sentuhkan ibu jari ke dagu.', "tips": 'Isyarat perempuan berada di bagian bawah wajah.'},
    'AYAH': {"deskripsi": 'Buka telapak tangan dengan jari terbuka, sentuhkan ibu jari ke dahi.', "tips": 'Isyarat laki-laki berada di bagian atas wajah.'},
    'KAKAK': {"deskripsi": 'Tunjuk orangnya, lalu angkat telapak tangan mendatar ke atas setinggi kepala.', "tips": 'Tangan di atas menandakan lebih tua.'},
    'ADIK': {"deskripsi": 'Tunjuk orangnya, lalu turunkan telapak tangan mendatar setinggi dada.', "tips": 'Tangan di bawah menandakan lebih muda.'},
    'TEMAN': {"deskripsi": 'Kaitkan jari telunjuk kanan dan kiri, lalu balik dan kaitkan lagi.', "tips": 'Dua jari yang saling bergandengan.'},
    'GURU': {"deskripsi": 'Kuncupkan jari kedua tangan di samping dahi lalu dorong ke depan, kemudian turunkan kedua telapak tangan sejajar di samping badan.', "tips": 'Gabungan isyarat "mengajar" dan "orang".'},
    'NAMA': {"deskripsi": 'Rapatkan telunjuk dan jari tengah kedua tangan (huruf H), lalu ketukkan tangan kanan di atas tangan kiri dua kali.', "tips": 'Bentuk silang kecil seperti tanda tangan.'},
    'RUMAH': {"deskripsi": 'Pertemukan ujung jari kedua tangan membentuk atap, lalu turunkan ke samping membentuk dinding.', "tips": 'Gambarkan bentuk atap dan dinding rumah.'},
    'SEKOLAH': {"deskripsi": 'Tepukkan telapak tangan kanan ke telapak tangan kiri dua kali.', "tips": 'Seperti guru bertepuk memanggil murid.'},
    'SENANG': {"deskripsi": 'Usapkan telapak tangan di depan dada memutar ke atas beberapa kali.', "tips": 'Wajah tersenyum.'},
    'SEDIH': {"deskripsi": 'Buka kedua telapak tangan di depan wajah lalu turunkan perlahan ke bawah.', "tips": 'Wajah murung, mulut melengkung ke bawah.'},
    'MARAH': {"deskripsi": 'Lengkungkan jari seperti cakar di depan wajah lalu tarik menjauh dengan tegas.', "tips": 'Alis berkerut.'},
    'TAKUT': {"deskripsi": 'Kepalkan kedua tangan di depan dada lalu buka cepat sambil menarik badan ke belakang.', "tips": 'Wajah terkejut.'},
    'SAKIT': {"deskripsi": 'Hadapkan kedua jari telunjuk saling berhadapan lalu putar berlawanan di bagian yang sakit.', "tips": 'Tunjukkan bagian tubuh yang sakit.'},
    'LAPAR': {"deskripsi": 'Bentuk huruf C, letakkan di bawah leher lalu turunkan ke perut.', "tips": 'Seperti menunjukkan perut yang kosong.'},
    'HAUS': {"deskripsi": 'Tarik ujung jari telunjuk dari dagu turun ke leher.', "tips": 'Seperti tenggorokan yang kering.'},
    'SUKA': {"deskripsi": 'Letakkan ibu jari dan jari tengah di dada, lalu tarik ke depan sambil merapatkan keduanya.', "tips": 'Wajah senang.'},
    'SAYANG': {"deskripsi": 'Silangkan kedua tangan di depan dada seperti memeluk diri sendiri.', "tips": 'Bisa juga dengan tangan 🤟 (ibu jari, telunjuk, kelingking terbuka).'},
    'BAGUS': {"deskripsi": 'Kepalkan tangan dan tegakkan ibu jari ke atas.', "tips": 'Jempol ke atas sambil tersenyum.'},
    'MAU': {"deskripsi": 'Buka kedua telapak tangan menghadap ke atas lalu tarik ke arah badan sambil sedikit menekuk jari.', "tips": 'Seperti meraih sesuatu yang diinginkan.'},
    'SELAMAT PAGI': {"deskripsi": 'Isyaratkan "selamat" (telapak dari dagu maju ke depan), lalu "pagi" (tangan kanan naik dari lengan kiri seperti matahari terbit).', "tips": 'Ucapkan saat bertemu di pagi hari.'},
    'SAMA-SAMA': {"deskripsi": 'Rapatkan kedua jari telunjuk berdampingan lalu gerakkan maju bersama.', "tips": 'Balasan untuk "terima kasih".'},
    'CUCI TANGAN': {"deskripsi": 'Gosokkan kedua telapak tangan memutar satu sama lain.', "tips": 'Seperti sedang mencuci tangan dengan sabun.'},
    'DUDUK': {"deskripsi": 'Letakkan telunjuk dan jari tengah kanan yang ditekuk di atas telunjuk dan jari tengah kiri.', "tips": 'Seperti kaki yang duduk di kursi.'},
    'PULANG': {"deskripsi": 'Kuncupkan jari di samping mulut lalu pindahkan ke pipi (isyarat rumah), sambil bergerak ke arah luar.', "tips": 'Menunjukkan kembali ke rumah.'},
    'PIPIS': {"deskripsi": 'Bentuk huruf T lalu goyangkan ke kiri-kanan (isyarat toilet).', "tips": 'Penting dipakai anak untuk minta izin ke kamar mandi.'},
}

# Kosakata keseharian siswa per kategori: nama kategori -> (ikon, [(kata, gambar), ...]).
# Dipersempit ke materi sehari-hari (masukan guru SLB): hewan, alat tulis, perasaan, bagian
# tubuh, dll. Gambar harus menggambarkan makna/situasi kata: emoji yang pas, atau "img:<nama>"
# (static/gambar/<nama>.webp) bila tidak ada emoji yang cocok.
# Dipakai di kamus, kuis kata, dan saran kata saat mengeja di kamera.
# Kata di CONTOH_KATA (Apel, Bola, ...) tidak diulang di sini; sibi/kosakata.py menggabungkannya
# sesuai KATEGORI_CONTOH.
KATA_BANTU = "Kata bantu"

KATEGORI = {
    "Sapaan": ("👋", [
        ("Halo", "👋"), ("Selamat pagi", "🌅"), ("Selamat siang", "🌞"), ("Selamat malam", "🌙"),
        ("Terima kasih", "🙏"), ("Sama-sama", "🤝"), ("Maaf", "🙇"), ("Tolong", "🆘"), ("Dadah", "👋"),
    ]),
    "Keluarga": ("👨‍👩‍👧", [
        ("Ayah", "👨"), ("Kakak", "👧"), ("Adik", "👶"), ("Kakek", "👴"), ("Nenek", "👵"),
        ("Teman", "🧑‍🤝‍🧑"), ("Guru", "🧑‍🏫"), ("Keluarga", "👨‍👩‍👧‍👦"),
    ]),
    "Perasaan": ("😊", [
        ("Senang", "😄"), ("Sedih", "😢"), ("Marah", "😠"), ("Takut", "😨"), ("Kaget", "😲"),
        ("Malu", "😳"), ("Sakit", "🤒"), ("Capek", "😩"), ("Ngantuk", "🥱"), ("Sayang", "🥰"),
        ("Lapar", "img:lapar"), ("Haus", "img:haus"), ("Kenyang", "img:kenyang"),
    ]),
    "Bagian tubuh": ("🙋", [
        ("Kepala", "img:kepala"), ("Rambut", "img:rambut"), ("Wajah", "img:wajah"), ("Telinga", "👂"),
        ("Hidung", "👃"), ("Mulut", "👄"), ("Gigi", "🦷"), ("Lidah", "👅"), ("Tangan", "✋"),
        ("Jari", "☝️"), ("Kaki", "🦶"), ("Perut", "img:perut"),
    ]),
    "Hewan": ("🐾", [
        ("Anjing", "🐶"), ("Bebek", "🦆"), ("Burung", "🐦"), ("Kelinci", "🐰"), ("Kambing", "🐐"),
        ("Monyet", "🐒"), ("Kupu-kupu", "🦋"), ("Semut", "🐜"), ("Kura-kura", "🐢"), ("Katak", "🐸"),
        ("Singa", "🦁"),
    ]),
    "Alat tulis & sekolah": ("✏️", [
        ("Sekolah", "🏫"), ("Pensil", "✏️"), ("Pulpen", "🖊️"), ("Penghapus", "img:penghapus"),
        ("Penggaris", "📏"), ("Krayon", "🖍️"), ("Gunting", "✂️"), ("Kertas", "📄"), ("Lem", "img:lem"),
        ("Meja", "img:meja"), ("Kursi", "🪑"), ("Papan tulis", "img:papan_tulis"),
    ]),
    "Makanan & minuman": ("🍚", [
        ("Susu", "🥛"), ("Air", "💧"), ("Teh", "🍵"), ("Jus", "🧃"), ("Telur", "🥚"), ("Mi", "🍜"),
        ("Kue", "🍰"), ("Biskuit", "🍪"), ("Permen", "🍬"), ("Es krim", "🍦"), ("Ayam goreng", "🍗"),
    ]),
    "Buah & sayur": ("🍎", [
        ("Mangga", "🥭"), ("Anggur", "🍇"), ("Semangka", "🍉"), ("Stroberi", "🍓"), ("Jagung", "🌽"),
        ("Tomat", "🍅"), ("Kentang", "🥔"),
    ]),
    "Pakaian": ("👕", [
        ("Baju", "👕"), ("Celana", "👖"), ("Kaus kaki", "🧦"), ("Jaket", "🧥"), ("Sandal", "img:sandal"),
        ("Kacamata", "👓"),
    ]),
    "Benda di rumah": ("🏠", [
        ("Kasur", "🛏️"), ("Bantal", "img:bantal"), ("Pintu", "🚪"), ("Jendela", "img:jendela"),
        ("Televisi", "📺"), ("Sendok", "🥄"), ("Piring", "🍽️"), ("Gelas", "img:gelas"), ("Sabun", "🧼"),
        ("Sikat gigi", "img:sikat_gigi"), ("Handuk", "img:handuk"), ("Kunci", "🔑"),
    ]),
    "Mainan": ("🧸", [
        ("Boneka", "🧸"), ("Balon", "🎈"),
    ]),
    "Kegiatan": ("🏃", [
        ("Makan", "img:makan"), ("Minum", "img:minum"), ("Tidur", "😴"), ("Mandi", "🛁"),
        ("Main", "img:main"), ("Belajar", "img:belajar"), ("Baca", "📖"), ("Tulis", "✍️"), ("Gambar", "🎨"),
        ("Lari", "🏃"), ("Jalan", "🚶"), ("Duduk", "img:duduk"), ("Berdiri", "🧍"), ("Berenang", "🏊"),
        ("Menari", "💃"), ("Berdoa", "🤲"), ("Pipis", "🚽"), ("Gosok gigi", "img:gosok_gigi"),
        ("Cuci tangan", "🧼"), ("Pergi", "🚸"), ("Pulang", "🏡"),
    ]),
    "Kendaraan": ("🚗", [
        ("Sepeda", "🚲"), ("Motor", "🏍️"), ("Bus", "🚌"), ("Kereta", "🚆"), ("Pesawat", "✈️"),
        ("Kapal", "🚢"), ("Truk", "🚚"), ("Ambulans", "🚑"),
    ]),
    "Alam": ("🌳", [
        ("Matahari", "☀️"), ("Bulan", "🌙"), ("Bintang", "⭐"), ("Awan", "☁️"), ("Pelangi", "🌈"),
        ("Pohon", "🌳"), ("Bunga", "🌸"),
    ]),
    "Warna": ("🎨", [
        ("Merah", "🔴"), ("Kuning", "🟡"), ("Hijau", "🟢"), ("Biru", "🔵"), ("Oranye", "🟠"),
        ("Ungu", "🟣"), ("Hitam", "⚫"), ("Putih", "⚪"), ("Cokelat muda", "🟤"),
    ]),
    "Angka": ("🔢", [
        ("Satu", "1️⃣"), ("Dua", "2️⃣"), ("Tiga", "3️⃣"), ("Empat", "4️⃣"), ("Lima", "5️⃣"),
        ("Enam", "6️⃣"), ("Tujuh", "7️⃣"), ("Delapan", "8️⃣"), ("Sembilan", "9️⃣"), ("Sepuluh", "🔟"),
    ]),
    # Kata bantu untuk menyusun kalimat. Tampil di kamus, tetapi tidak dipakai sebagai
    # soal kuis kata bergambar (maknanya abstrak).
    KATA_BANTU: ("💬", [
        ("Saya", "🙋"), ("Kamu", "👉"), ("Mau", "🙋‍♀️"), ("Sudah", "✅"), ("Ini", "👇"), ("Itu", "👆"),
        ("Ke", "➡️"), ("Ayo", "🙌"), ("Sedang", "⏳"), ("Suka", "❤️"), ("Lucu", "😆"),
        ("Siapa", "❓"), ("Nama", "🏷️"), ("Bisa", "💪"),
    ]),
}

# Kategori untuk contoh kata per huruf (CONTOH_KATA) agar ikut tampil di kamus per kategori.
KATEGORI_CONTOH = {
    "Hewan": ["Ayam", "Cicak", "Domba", "Elang", "Flamingo", "Gajah", "Harimau", "Ikan", "Kucing",
              "Kuda", "Sapi", "Ular", "Udang", "Zebra"],
    "Makanan & minuman": ["Cokelat", "Nasi", "Roti"],
    "Buah & sayur": ["Apel", "Jeruk", "Nanas", "Pisang", "Wortel"],
    "Keluarga": ["Ibu"],
    "Bagian tubuh": ["Mata"],
    "Alat tulis & sekolah": ["Buku", "Tas"],
    "Pakaian": ["Sepatu", "Topi"],
    "Benda di rumah": ["Ember", "Foto", "Jam", "Lampu", "Obat", "Payung", "Quran", "Rumah", "Vas",
                       "Wajan"],
    "Mainan": ["Bola", "Gitar", "Layang-layang", "Voli", "Xilofon", "Yoyo"],
    "Kendaraan": ["Mobil"],
    "Alam": ["Daun", "Hujan", "Ombak"],
}

# Kalimat sehari-hari siswa: (kalimat, gambar). Dipakai di kamus, kuis kalimat, dan saran
# kalimat di kamera. Semua katanya ada di kamus (dicek di tests/test_content.py), jadi kuis
# kalimat hanya memakai kata yang sudah dipelajari.
KALIMAT = [
    ("Selamat pagi, Ibu.", "🌅"),
    ("Selamat malam, Ayah.", "🌙"),
    ("Halo, teman.", "👋"),
    ("Terima kasih, Guru.", "🙏"),
    ("Siapa nama kamu?", "🏷️"),
    ("Saya lapar.", "img:lapar"),
    ("Saya haus.", "img:haus"),
    ("Saya sudah kenyang.", "img:kenyang"),
    ("Saya senang.", "😄"),
    ("Saya sedih.", "😢"),
    ("Saya takut.", "😨"),
    ("Saya sakit perut.", "🤒"),
    ("Saya mau makan.", "img:makan"),
    ("Saya mau minum air.", "img:minum"),
    ("Saya mau tidur.", "😴"),
    ("Saya mau mandi.", "🛁"),
    ("Saya mau pipis.", "🚽"),
    ("Ayo cuci tangan.", "🧼"),
    ("Ayo gosok gigi.", "img:gosok_gigi"),
    ("Ayo main bola.", "⚽"),
    ("Ayo belajar.", "img:belajar"),
    ("Saya pergi ke sekolah.", "🏫"),
    ("Saya mau pulang.", "🏡"),
    ("Ini buku saya.", "📕"),
    ("Ini pensil saya.", "✏️"),
    ("Saya suka apel.", "🍎"),
    ("Kucing itu lucu.", "🐱"),
    ("Adik sedang tidur.", "👶"),
    ("Ayah baca buku.", "📖"),
    ("Kakak main sepeda.", "🚲"),
    ("Saya sayang Ibu.", "🥰"),
    ("Saya bisa.", "💪"),
]

# Kamus bergambar di aplikasi HP (revisi 19 Des 2026): sedikit kata tapi berkualitas, semua
# dengan FOTO realistis (static/foto_kamus/<nama>.webp, dibuat dengan Canva AI gaya foto asli),
# bukan emoji, karena banyak siswa SD Tuli belum lancar membaca. Hanya 5 kategori ini.
# nama kategori -> [(kata, nama_foto), ...]; foto kata pertama dipakai sebagai ikon kategori.
KAMUS = {
    "Keluarga": [
        ("Ayah", "ayah"), ("Ibu", "ibu"), ("Kakak", "kakak"), ("Adik", "adik"),
        ("Kakek", "kakek"), ("Nenek", "nenek"), ("Keluarga", "keluarga"),
    ],
    "Perasaan": [
        ("Senang", "senang"), ("Sedih", "sedih"), ("Marah", "marah"), ("Takut", "takut"),
        ("Sakit", "sakit"), ("Ngantuk", "ngantuk"), ("Lapar", "lapar"), ("Haus", "haus"),
    ],
    "Bagian tubuh": [
        ("Kepala", "kepala"), ("Rambut", "rambut"), ("Mata", "mata"), ("Telinga", "telinga"),
        ("Hidung", "hidung"), ("Mulut", "mulut"), ("Gigi", "gigi"), ("Tangan", "tangan"), ("Kaki", "kaki"),
    ],
    "Hewan": [
        ("Kucing", "kucing"), ("Ayam", "ayam"), ("Ikan", "ikan"), ("Burung", "burung"),
        ("Bebek", "bebek"), ("Kambing", "kambing"), ("Sapi", "sapi"), ("Kelinci", "kelinci"),
    ],
    "Buah & sayur": [
        ("Apel", "apel"), ("Pisang", "pisang"), ("Jeruk", "jeruk"), ("Mangga", "mangga"),
        ("Semangka", "semangka"), ("Wortel", "wortel"), ("Tomat", "tomat"), ("Jagung", "jagung"),
    ],
}

# Kalimat sehari-hari di kamus HP: fokus pada VIDEO orang asli memperagakan isyarat SIBI
# (static/video_kalimat/<nama>.mp4, direkam guru/tim), plus suara. Bila videonya belum ada,
# aplikasi menampilkan maskot "video sedang disiapkan". Lihat PANDUAN_REKAM.md.
KAMUS_KALIMAT = [  # kalimat perkenalan diri & sopan santun yang sering dipakai anak di kelas
    ("Nama saya", "nama_saya"),
    ("Alamat saya", "alamat_saya"),
    ("Hobi saya", "hobi_saya"),
    ("Kelas saya", "kelas_saya"),
    ("Terima kasih", "terima_kasih"),
    ("Tolong", "tolong"),
    ("Sama-sama", "sama_sama"),
    ("Maaf", "maaf"),
]

# Kalimat kuis HP: setiap kalimat punya FOTO Kamus yang menggambarkannya persis
# (static/foto_kamus/<foto>.webp), dan satu kata kunci (kata yang berganti antar-kalimat
# sepola). (kalimat, foto, kata_kunci). Pola sama ("Saya ...", "Ini ... saya.") sengaja dipakai
# agar pilihan jawaban mirip dan anak harus membaca kata kuncinya, bukan menebak dari awal.
KUIS_KALIMAT = [
    *[(f"Saya {k}.", k, k) for k in ("senang", "sedih", "marah", "takut", "sakit", "ngantuk", "lapar", "haus")],
    *[(f"Ini {k} saya.", k, k) for k in ("ayah", "ibu", "kakak", "adik", "kakek", "nenek", "keluarga")],
    *[(f"Ini {k} saya.", k, k) for k in ("mata", "telinga", "hidung", "mulut", "gigi", "tangan", "kaki")],
    *[(f"Ini {k}.", k, k) for k in ("kucing", "ayam", "ikan", "burung", "bebek", "kambing", "sapi", "kelinci")],
    *[(f"Saya suka {k}.", k, k) for k in ("apel", "pisang", "jeruk", "mangga", "semangka", "wortel", "tomat", "jagung")],
]

# Suara pemandu kuis HP (suara manusia neural, dibuat tools/build_suara.py) agar anak
# tertarik: pujian saat benar, semangat saat salah, dan sorakan di akhir sesi.
SUARA_KUIS = {
    "mulai": ["Ayo mulai!"],
    "benar": ["Hebat!", "Pintar!", "Betul sekali!", "Keren!", "Mantap!"],
    "beruntun": ["Wah, benar terus!", "Luar biasa, kamu hebat!"],
    "salah": ["Hampir benar. Ayo lihat lagi.", "Tidak apa-apa. Ini jawabannya."],
    "sempurna": ["Sempurna! Semua benar!"],
    "lulus": ["Hore, kamu lulus!"],
    "hampir": ["Bagus! Sedikit lagi."],
    "coba": ["Ayo coba lagi. Kamu pasti bisa!"],
    "naik": ["Hore! Level baru terbuka!"],
}

# Isyarat sederhana yang dikenali kamera di mode "Isyarat kata" (sibi/core/classifier_word.py
# dan mobile/www/kamera.js). jenis "diam" = tahan bentuk tangan ±1 detik; "gerak" = lakukan
# gerakannya. Ini bentuk sederhana agar bisa dibaca kamera, bukan pengganti kamus SIBI.
KATA_KAMERA = {
    "HALO": {"emoji": "👋", "jenis": "gerak", "cara": "Buka telapak tangan, lalu lambaikan ke kiri-kanan."},
    "YA": {"emoji": "✅", "jenis": "gerak", "cara": "Kepalkan tangan, lalu anggukkan naik-turun."},
    "TIDAK": {"emoji": "🙅", "jenis": "gerak", "cara": "Tegakkan jari telunjuk, lalu goyangkan ke kiri-kanan."},
    "MAKAN": {"emoji": "🍽️", "jenis": "gerak", "cara": "Kuncupkan semua ujung jari, lalu ketuk-ketukkan maju-mundur ke arah mulut."},
    "TERIMA KASIH": {"emoji": "🙏", "jenis": "gerak", "cara": "Telapak terbuka di dagu, lalu turunkan ke depan."},
    "MAAF": {"emoji": "🙇", "jenis": "gerak", "cara": "Kepalkan tangan, lalu putar melingkar di depan dada."},
    "SAYA": {"emoji": "🙋", "jenis": "gerak", "cara": "Tunjuk dengan telunjuk, lalu tarik ke bawah ke arah dada."},
    "BAGUS": {"emoji": "👍", "jenis": "diam", "cara": "Kepalkan tangan dan tegakkan ibu jari ke atas."},
    "SAYANG": {"emoji": "🤟", "jenis": "diam", "cara": "Buka ibu jari, telunjuk, dan kelingking; lipat jari tengah dan manis."},
    "TELEPON": {"emoji": "🤙", "jenis": "diam", "cara": "Buka ibu jari dan kelingking saja, seperti memegang telepon."},
    "SATU": {"emoji": "1️⃣", "jenis": "diam", "cara": "Tegakkan jari telunjuk saja."},
    "DUA": {"emoji": "2️⃣", "jenis": "diam", "cara": "Tegakkan telunjuk dan jari tengah."},
    "TIGA": {"emoji": "3️⃣", "jenis": "diam", "cara": "Tegakkan tiga jari (telunjuk, tengah, manis)."},
    "EMPAT": {"emoji": "4️⃣", "jenis": "diam", "cara": "Tegakkan empat jari, ibu jari dilipat."},
    "LIMA": {"emoji": "5️⃣", "jenis": "diam", "cara": "Buka kelima jari dan tahan diam."},
}
