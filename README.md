# Nalarin Learn

Situs belajar Kurikulum Merdeka untuk Kelas 7–12 dan TKA, bergaya Khan Academy. Tanpa akun dan tanpa iklan. Statistik pengunjung memakai Google Analytics 4 (lihat `js/analitik.js` dan `privasi.html`). Kuis latihan memakai **Nalarin Kuis** di folder `Kuis/`.

Materi ditulis sebagai teks biasa (`.md`) dengan rumus LaTeX. Skrip `scripts/bangun.js` memeriksa naskahnya, lalu mengubahnya menjadi halaman web.

## Perintah sehari-hari

| Perintah | Gunanya |
|---|---|
| `node scripts/bangun.js --lihat` | Membuka situs di komputer sendiri, `http://localhost:8000`. Simpan naskah, muat ulang halamannya, hasilnya langsung tampil |
| `node scripts/bangun.js` | Mengubah semua naskah menjadi `bab.json` dan memperbarui `katalog.json`. Jalankan sebelum commit |
| `node scripts/bangun.js --situs` | Membuat situs siap terbit di `_situs/` |

Perlu Node.js 20 dan Python 3.12 atau yang lebih baru. Tidak ada pustaka yang perlu dipasang; KaTeX untuk memeriksa rumus sudah ada di `scripts/pustaka/`. Di Windows, ganti `python3` di panduan ini dengan `python -X utf8`.

## Struktur

```
nalarin-learn-html/
├── index.html            ← beranda (jenjang › kelas › mapel) dan halaman kursus (?kelas=…&mapel=…)
├── bab.html              ← halaman bab (?bab=…&p=…), juga cetakan untuk halaman jadi di _situs/
├── dukung.html           ← cara mendukung Nalarin lewat donasi (trakteer.id/nalarin-edu)
├── tentang.html          ← cara materi dibuat (AI dan sumbernya) dan cara melaporkan kesalahan
├── privasi.html          ← data apa saja yang dikumpulkan, dan tombol mematikan statistik
├── css/learn.css         ← tampilan situs (warna sama dengan Nalarin Kuis, warna per mapel)
├── css/sim.css           ← tampilan bersama untuk simulasi
├── js/umum.js            ← tema, penyaring HTML, jejak belajar (hanya di perangkat siswa), pemuat katalog
├── js/analitik.js        ← statistik pengunjung (Google Analytics 4); Measurement ID diisi di ID_GA
├── js/beranda.js         ← beranda, pencarian, halaman kursus
├── js/blok.js            ← bentuk semua jenis blok pelajaran, dipakai situs dan skrip bangun
├── js/pelajaran.js       ← tombol di halaman pelajaran: langkah contoh, cek pemahaman, tebakan, simulasi, cetak
├── js/alat.js            ← perkakas alat 2D, misi, dan catatan tebakan (hanya di perangkat siswa)
├── js/sim3d.js           ← kerangka simulasi 3D (three.js)
├── js/bab.js             ← halaman bab yang membaca bab.json
├── js/sim.js             ← perkakas simulasi (bidang koordinat, panah, titik geser)
├── assets/               ← logo Nalarin dan ikon mapel serta bab (dibuat scripts/buat_ikon.py)
├── katalog.json          ← daftar semua bab (dibuat otomatis)
├── buku.json             ← tautan PDF buku resmi untuk tombol unduh di halaman bab
├── buat-katalog.py       ← menyamakan bab dengan kuis dan menulis katalog.json
├── scripts/              ← skrip bangun dan pemeriksa, lihat "Memeriksa materi"
├── contoh/               ← 10 halaman contoh dengan gaya baru, dan halaman Main simulasi
├── rencana/              ← rencana penulisan ulang, mulai dari Kelas 7
├── materi/               ← isi materi, folder sama persis dengan Kuis/
│   └── Kelas8/Matematika/01 Bilangan Berpangkat/
│       ├── bab.md        ← judul dan ringkasan bab
│       ├── 01-konsep-pangkat-bulat-positif.md   ← satu berkas per pelajaran
│       ├── bab.json      ← dibuat otomatis dari berkas .md, jangan diubah
│       ├── gambar/       ← gambar bab
│       ├── sim/          ← simulasi HTML bab
│       ├── alat/         ← alat 2D untuk kotak :::alat
│       └── uji-alat.js   ← langkah menyelesaikan misi, dijalankan contoh/uji/cek.js learn
├── _situs/               ← situs siap terbit (dibuat otomatis, tidak ikut git)
└── Kuis/                 ← Nalarin Kuis (aplikasi terpisah, repositori git sendiri)
```

Bab yang belum punya `bab.md` masih memakai format lama: `bab.json`-nya ditulis langsung ([lihat di bawah](#format-babjson-bab-lama)).

## Menulis materi

Pelajaran baru ditulis dengan [gaya baru](#pelajaran-gaya-baru). Patokannya [halaman contoh](contoh/README.md), dan urutan kerjanya di [rencana](rencana/nalarin-learn.md).

Contoh lengkap: `materi/Kelas7/IPA/04 Gerak dan Gaya/` (gaya baru) dan `materi/Kelas8/Matematika/01 Bilangan Berpangkat/` (sebelum gaya baru).

### Berkas bab dan pelajaran

`bab.md` berisi data bab. Teks di bawahnya hanya catatan untuk penulis dan tidak tampil di situs.

```markdown
---
judul: Bilangan Berpangkat
ringkasan: Satu kalimat untuk halaman kursus.
status: lengkap
---
Sumber: buku siswa Matematika Kelas VIII, Bab 1, halaman 1–44.
```

`status` berisi `lengkap` atau `draf`. `nomor` boleh ditambahkan; bawaannya angka di depan nama folder.

Setiap pelajaran satu berkas, misalnya `04-pangkat-nol-dan-negatif.md`. Angka di depan menentukan urutannya. Teks setelahnya menjadi alamat pelajaran, jadi jangan diubah setelah terbit.

```markdown
---
judul: Pangkat Nol dan Pangkat Negatif
soal: 2, 14
---
$2^3$ berarti ada tiga faktor 2. Lalu apa arti $2^0$?

![Tangga menurun dari 8, lalu 4, 2, 1, dan setengah](gambar/tangga-pangkat.svg "Setiap turun satu anak tangga, nilainya dibagi 2."){520}

:::rumus Pangkat nol dan negatif
$$a^0 = 1$$
$$a^{-n} = \frac{1}{a^n}$$
:::

:::contoh
Tentukan nilai $2^{-3} + 7^0$.

1. Pangkat negatif menjadi kebalikan: $2^{-3} = \frac18$.
2. Pangkat nol bernilai 1, jadi jumlahnya $\frac18 + 1 = 1\frac18$.

Jawaban: $1\frac18$
:::

:::cek
Nilai dari $3^{-2}$ adalah …

- [ ] $-9$
- [ ] $-6$
- [x] $\frac19$
- [ ] $\frac16$

Petunjuk: Pangkat negatif berarti kebalikan dari $3^2$.
Pembahasan: $3^{-2} = \frac{1}{3^2} = \frac19$.
:::
```

`soal` mencatat nomor soal kuis yang diajarkan pelajaran itu. Kalau babnya punya beberapa paket, pisahkan dengan `|`: `soal: 5, 13 | 2` berarti nomor 5 dan 13 di paket pertama, nomor 2 di paket kedua.

### Tata tulis

| Tulis | Hasil |
|---|---|
| `$a^2$` | rumus di dalam kalimat |
| `$$a^2 + b^2 = c^2$$` di baris sendiri | rumus besar di tengah |
| `**tebal**`, `*miring*`, `` `kode` `` | tebal, miring, kode |
| `## Subjudul`, `### Subjudul kecil` | subjudul |
| `- isi` atau `1. isi` | daftar; sambungannya menjorok 2 spasi |
| `\| A \| B \|`, lalu `\|---\|---\|`, lalu isinya | tabel; `:--:` rata tengah, `--:` rata kanan |
| `![penjelasan](gambar/x.svg "Keterangan"){520}` | gambar, lebar maksimal 520 piksel |
| `[teks](https://…)` | tautan ke luar |
| `[teks](#gaya-gesek)` | tautan ke pelajaran lain di bab yang sama |
| `[teks](/Kelas7/IPA/04 Gerak dan Gaya#gaya-gesek)` | tautan ke pelajaran di bab lain |
| `<sub>`, `<sup>`, `<u>`, `<mark>`, `<small>`, `<br>` | hanya HTML ini yang boleh |
| `<!-- catatan -->` | tidak tampil |
| `\*` | tanda bintang biasa; berlaku untuk tanda baca lain |

### Kotak

Buka dengan `:::jenis Judul`, tutup dengan `:::` di baris sendiri. Kotak tidak boleh ditaruh di dalam kotak lain.

| Kotak | Isi |
|---|---|
| `:::rumus`, `:::definisi`, `:::info`, `:::tips`, `:::awas`, `:::konteks`, `:::sejarah` | kartu berwarna |
| `:::contoh` | soal, langkah bernomor `1.`, lalu `Jawaban:` |
| `:::cek` | pertanyaan, pilihan `- [ ]` dengan tepat satu `- [x]`, `Petunjuk:`, lalu `Pembahasan:` |
| `:::alur Judul` | bagan alir: satu langkah per baris, `**langkah penting**`, dan cabang `- …` di akhir |
| `:::sim sim/nama.html 640 Judul` | simulasi setinggi 640 piksel; isi kotaknya tugas untuk siswa |
| `:::rangkuman Judul` | lembar yang bisa dicetak: satu kalimat pembuka, lalu kotak `### Judul` |
| `:::video https://youtu.be/… Judul` | video YouTube; nama kanalnya ditulis `Kanal: …` |
| `:::kuis` | ajakan mengerjakan kuis dengan kalimat sendiri. Tanpa ini, kartunya tetap muncul di akhir bab |

### Pelajaran gaya baru

Pelajaran yang punya `pola:` di kepalanya memakai bagian, kotak, dan syarat gaya baru. Pelajaran tanpa `pola:` tidak berubah.

```markdown
---
judul: Gerak Lurus Beraturan
soal: 9 | 4
ringkas: Satu atau dua kalimat yang membuat penasaran.
pola: sains
sampul: gambar/kereta.webp
skrip: gerak
lama: glb, gerak-konstan
---
## Masalah | Kereta ini selalu tiba tepat waktu

…
```

| Kepala | Gunanya |
|---|---|
| `ringkas` | Kalimat di bawah judul. Wajib |
| `pola` | Susunan bagian mapelnya, dari `scripts/pola.json` (`sains`, `matematika`, dan seterusnya; `rangkuman` untuk pelajaran terakhir) |
| `sampul` | Gambar untuk kartu pelajaran |
| `skrip` | Nama berkas alat 2D di folder `alat/`, tanpa `.js` |
| `lama` | Alamat pelajaran lama yang isinya digabung ke sini. Siapa pun yang membuka alamat itu sampai ke pelajaran ini. Boleh juga dipakai tanpa `pola` |

Setiap bagian ditulis `## Nama bagian | Judulnya`. Bagian yang tidak cocok boleh dilewati, tetapi urutannya tidak ditukar.

| Kotak | Isinya |
|---|---|
| `tanya` | Pertanyaan besar yang dijawab halaman itu |
| `tebak <id>` | Pertanyaan, pilihan `- …` dengan satu `- * …` yang benar, lalu `terbukti:` dan `meleset:` |
| `cerita` | Tiap panel `### Tahun · Tempat`, baris `gambar: berkas teks alternatif`, lalu teksnya. Panel terakhir `### Sumber` |
| `lab <id> <foto> <Judul>` | Kartu simulasi 3D: `alt:`, kalimat pembuka, beberapa `misi: kunci \| kalimat`, lalu `### Hasil` untuk yang tidak bisa membukanya |
| `alat <nama> <Judul>` | Alat 2D di dalam halaman. Isinya satu kalimat petunjuk, dan boleh beberapa `misi: kunci \| kalimat` |
| `nyata` | Kartu contoh sehari-hari: `### Judul`, `ikon:` atau `gambar:`, lalu teks |
| `bertahap` | Tepat tiga `###`: contoh jadi (langkah `1.`), langkah rumpang (`[[jawaban\|jawaban lain]]`), dan soal sendiri (`jawab:`, `satuan:`, beberapa `keliru: angka \| petunjuk`, `bahas:`). Boleh `gambar: berkas.svg` |
| `jebakan` | Tiap `### Judul` punya `salah:`, `benar:`, lalu alasannya |
| `sisi` | Satu kejadian dari beberapa sisi, satu tab per `###`, boleh `gambar: berkas.svg` |
| `svg <berkas>` | Diagram yang warnanya ikut tema, diikuti keterangan. Boleh `latar: berkas.webp`: render Blender di bawah panah dan tulisannya, ukurannya sebanding |

Gambar `.webp` atau `.png` tampil selebar halaman; ukurannya dibaca otomatis.

**Alat 2D** digambar `alat/<skrip>.js` dengan `Alat.buat('nama', isi => { … })`. Perkakasnya di `js/alat.js`. Kalau alatnya punya misi, laporkan keadaannya dengan `Alat.lapor(isi, {…})`, lalu tulis ujinya: `Alat.misi('nama', {kunci: k => k.gaya === 20})`.

**Simulasi 3D** digambar `sim/<nama>.js` dengan `Sim(async S => { … })`. Halamannya, `sim/<nama>.html`, dibuat otomatis oleh `bangun.js`.

**Simulasi lama** di `:::sim` juga boleh punya baris `misi:`. Simulasinya memanggil `Sim.misi('kunci')` saat misinya selesai, dan namanya di `uji-alat.js` adalah nama berkas simulasinya.

Setiap misi harus bisa diselesaikan dan tidak boleh selesai sendiri saat halamannya dibuka. Tulis langkahnya di `uji-alat.js`, lalu jalankan `node contoh/uji/cek.js learn <alamat>`.

### Rumus dan satuan

- Semua rumus ditulis dengan LaTeX di antara `$`. Yang diketik biasa, seperti `x²`, `√2`, atau `v = 10`, ditolak.
- Satuan ditulis di luar rumus: `$a = 3$ m/s²`, `9 m²`. Satuan masuk ke dalam rumus hanya kalau ikut dihitung: `$72 \text{ km/jam} = 20 \text{ m/s}$`.
- Titik kali di dalam teks rumus ditulis di luar `\text{}`: `\text{ kg}\cdot\text{m/s}^2`.
- Tanda persen di dalam rumus ditulis `\%`. Hasil pembulatan memakai `\approx`, bukan `=`.
- Koma desimal ditulis biasa, `$2,5$`. Jaraknya dirapikan otomatis, dan angka tidak akan terpisah baris dari satuannya.
- `$` bukan lambang uang. Tulis "dolar AS" atau "USD".
- Rumus yang sengaja salah ditaruh di kolom tabel berjudul "Salah" atau diikuti kata "salah", supaya `cek_hitungan.py` tidak menganggapnya keliru.

### Gambar

- Buat SVG dengan `viewBox` selebar 360, huruf minimal 12 (hanya pangkat dan indeks yang boleh lebih kecil), dan latar putih. Dengan ukuran itu tulisannya terbaca di HP tanpa diperbesar.
- Di tema gelap warnanya dibalik otomatis. Tulis `{asli}` atau `{520 asli}` kalau warnanya harus tetap, misalnya untuk foto.
- Penjelasan di dalam `[…]` wajib diisi untuk siswa yang memakai pembaca layar.
- Gambar berdiri di baris sendiri, bukan di dalam kotak atau daftar.

### Kalau ada yang salah

Skrip berhenti dan menyebut berkas serta nomor barisnya, misalnya:

```
materi/Kelas8/Matematika/01 Bilangan Berpangkat/04-pangkat-nol-dan-negatif.md:11
    rumus gagal: Unexpected end of input in a macro argument, expected '}' at end of input: … = \frac{1}{a^n
```

Yang ditangkap antara lain rumus yang gagal, tanda yang tidak punya pasangan, gambar atau tautan yang tidak ada, dan cek pemahaman tanpa kunci.

### Syarat bab naskah

Diperiksa `scripts/cek_kualitas.py` untuk semua bab yang punya `bab.md`:

| Bagian | Syarat |
|---|---|
| Panjang * | 100–400 kata materi per pelajaran |
| Visual * | ada gambar, simulasi, atau bagan alir. Di mapel bahasa, tabel juga dihitung |
| Latihan * | ada cek pemahaman, dan ada contoh berlangkah kalau pelajarannya punya kartu rumus |
| Kartu berwarna | paling banyak 4, dan paling banyak 2 jenis dari konteks, sejarah, definisi, dan rumus |
| Kartu sejarah | ada tautan sumbernya |
| Kuis | semua soal di semua paket tercantum di `soal:`. Contoh dan cek tidak boleh sama dengan soalnya |

\* Tidak berlaku untuk pelajaran yang memuat `:::rangkuman` atau `:::kuis`.

Pelajaran yang punya `pola:` memakai syarat ini sebagai ganti baris yang bertanda *:

| Bagian | Syarat |
|---|---|
| Panjang | 100–650 kata materi. Soal, contoh, cek, tebakan, dan hasil simulasi tidak dihitung |
| Paragraf berturut-turut | paling banyak 50 kata sebelum ada gambar, alat, kotak, daftar, atau rumus |
| Gambar, alat, dan latihan | paling sedikit 3, dan paling sedikit 1 bisa dicoba: alat, simulasi, tebakan, atau contoh bertahap |
| Cek pemahaman | paling sedikit 2 |
| Contoh berlangkah | ada kalau pelajarannya punya kartu rumus |
| Cerita penemuan | satu per bab, kecuali mapel bahasa |

### Mengubah bab lama menjadi naskah

Tambahkan `bab.md` dan berkas pelajarannya di folder bab, lalu jalankan `node scripts/bangun.js`. `bab.json` lama langsung diganti. Pakai lagi alamat pelajaran yang lama supaya tautan yang sudah dibagikan tetap terbuka.

## Bab materi = bab kuis

Setiap folder kuis di `Kuis/` menjadi satu bab dengan folder yang **sama** di `materi/`:

```
Kuis/Kelas11/Fisika/01 Vektor/soal.json   →   materi/Kelas11/Fisika/01 Vektor/
```

Setelah menambah atau mengganti kuis:

```bash
python3 Kuis/buat-daftar.py   # perbarui daftar kuis
python3 buat-katalog.py       # samakan bab materi dan tulis katalog.json
```

`buat-katalog.py` membuat `bab.json` berisi teks contoh (status `"draf"`) untuk kuis yang belum punya materi. Bab draf memiliki pemberitahuan "Materi masih draf", dan `cek_kualitas.py` gagal sampai isinya ditulis. Skrip juga memeriksa jenis blok, berkas gambar dan simulasi yang dirujuk, kunci jawaban cek pemahaman, serta folder materi yang kuisnya sudah tidak ada.

Bab unggulan di beranda diatur lewat `"unggulan"` di `katalog.json` (bawaan: `Kelas11/Fisika/01 Vektor`).

## Buku resmi

Setiap halaman bab Kelas 7–12 punya tombol **Unduh buku resmi** yang membuka PDF di server Kemendikdasmen ([SIBI](https://buku.kemendikdasmen.go.id)). Tautannya ada di `buku.json`, satu baris per buku Kelas 7–12, dan dicocokkan dengan kelas dan mapel bab. Bab TKA tidak memakai tombol ini.

Buku tidak boleh disebarluaskan, jadi situs hanya menautkan ke sumber resminya. PDF di `_Source/` adalah arsip di komputer sendiri dan tidak ikut git maupun `_situs/`. Kalau tautan resmi berubah, cukup perbarui `buku.json`. `scripts/validate_content.py` gagal bila ada bab Kelas 7–12 yang bukunya belum terdaftar.

## Format `bab.json` (bab lama)

Berlaku untuk bab yang belum punya `bab.md`.

```json
{
  "title": "Vektor",
  "summary": "Ringkasan satu kalimat untuk halaman kursus.",
  "status": "lengkap",
  "lessons": [
    { "id": "komponen-vektor", "title": "Komponen vektor", "kind": "simulasi", "duration": "15 menit",
      "blocks": [ { "type": "text", "html": "<p>…</p>" } ] }
  ]
}
```

| Kolom | Keterangan |
|---|---|
| `status` | `"lengkap"` atau `"draf"` |
| `no` | opsional, nomor bab. Bawaan: angka di depan nama folder (`01 Vektor` → 1) |
| `lessons[].id` | dipakai di alamat pelajaran, harus unik |
| `lessons[].kind` | ikon pelajaran: `artikel`, `video`, `simulasi`, atau `latihan` |

| `type` | Kolom | Hasil |
|---|---|---|
| `h` | `text`, `level` (2/3) | subjudul |
| `text` | `html` | paragraf, daftar, tabel (HTML) |
| `image` | `src`, `alt`, `caption`, `width` | gambar dari folder bab, misalnya `"gambar/komponen.svg"` |
| `callout` | `variant` (`rumus`, `definisi`, `info`, `tips`, `awas`, `konteks`, `sejarah`), `title`, `html` | kotak berwarna |
| `alur` | `title`, `items` (`html`, `penting`), `cabang` | bagan alir |
| `video` | `youtube` (ID video), `title`, `channel`, `start` | video YouTube, baru dimuat (youtube-nocookie) setelah diklik |
| `sim` | `src`, `title`, `height`, `caption` | simulasi HTML dalam bingkai, ada tombol layar penuh |
| `check` | `question`, `options`, `answer`, `hint`, `explanation` | cek pemahaman; siswa mencoba sampai benar |
| `example` | `title`, `question`, `steps` (array), `answer` | contoh soal, langkah dibuka satu per satu |
| `cheatsheet` | `title`, `subtitle`, `html` | lembar rangkuman yang bisa dicetak |
| `kuis` | `text` | kartu ajakan mengerjakan kuis bab ini |

Rumus di JSON ditulis `\( … \)` di dalam baris dan `\[ … \]` di baris sendiri, dengan garis miring terbalik dua kali: `"\\(A_x = A\\cos\\theta\\)"`.

## Membuat simulasi

Satu simulasi = satu berkas HTML di `sim/` milik bab. Muat perkakas bersama (lima tingkat ke atas dari `materi/Kelas/Mapel/Bab/sim/`):

```html
<link rel="stylesheet" href="../../../../../css/sim.css">
<script src="../../../../../js/sim.js"></script>
```

`sim.js` menyediakan:

- **Tema otomatis**: mengikuti terang/gelap halaman induk, dan selalu terang saat dicetak.
- **Tinggi otomatis**: bingkai menyesuaikan tinggi isi simulasi.
- `Sim.plane(svg, {xmin, xmax, ymin, ymax, scale})`: bidang koordinat dengan `grid()`, `arrow()`, `arc()`, `handle()`, dan `draggable()`.
- `Sim.fmt(angka)` untuk format angka Indonesia (`2,5`, `−3`).

Di HP simulasi hanya selebar 335 piksel, jadi pakai `viewBox` selebar 360 dengan huruf minimal 13. Coba di lebar itu, di tema terang dan gelap.

Contoh untuk HP: `gerak-mobil.html` dan `dorong-kotak.html` di `materi/Kelas7/IPA/04 Gerak dan Gaya/sim/`. Contoh bidang koordinat dan permainan: `materi/Kelas11/Fisika/01 Vektor/sim/`.

## Memeriksa materi

```bash
node scripts/bangun.js --cek          # naskah benar dan bab.json sudah diperbarui
python3 scripts/validate_content.py   # struktur materi, berkas yang dirujuk, buku resmi
python3 scripts/cek_kualitas.py       # semua rumus, mutu materi, dan syarat bab naskah
python3 scripts/cek_hitungan.py       # hitung ulang persamaan di semua bab naskah
node scripts/uji_markdown.js          # hanya perlu setelah mengubah scripts/markdown.js
```

Semuanya juga dijalankan GitHub Actions di setiap push ke `main`, `SD`, `SMP`, `SMA`, dan `SMK`, dan di setiap pull request. Angka "rem" di `cek_kualitas.py` tidak boleh naik; setelah masalah lama berkurang, simpan angka barunya dengan `--perbarui-baseline`.

`cek_hitungan.py` menampilkan persamaan yang tidak bisa dipastikan kalau diberi `--rinci`. `scripts/audit_content.py` mencari contoh dan pembahasan yang tampak generik. Skrip tidak menggantikan tinjauan guru atas kebenaran materi.

## Menerbitkan

Ada dua cara, dan alamat lama tetap berfungsi di keduanya.

1. **Seluruh folder**, seperti selama ini. Halaman bab membaca `bab.json`, lalu rumusnya digambar di HP siswa. Yang perlu dilakukan hanya `node scripts/bangun.js` sebelum commit.
2. **Isi `_situs/`**, dari `node scripts/bangun.js --situs`. Setiap pelajaran menjadi halaman sendiri dengan rumus yang sudah jadi, sehingga lebih cepat terbuka di HP dan bisa dibaca mesin pencari. Coba dulu dengan `node scripts/bangun.js --lihat situs`.

`.nojekyll` membuat GitHub Pages menerbitkan berkas apa adanya, tanpa mengolah naskah `.md`.

Huruf (Google Fonts), KaTeX, dan video (YouTube) dimuat dari internet.
