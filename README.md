# Nalarin Learn

Situs belajar Matematika dan IPA Kurikulum Merdeka, bergaya Khan Academy. Cukup HTML, CSS, JS, dan JSON: tanpa database, tanpa akun, tanpa pelacakan. Kuis latihan memakai **Nalarin Kuis** di folder `Kuis/`.

## Struktur

```
nalarin-learn/
├── index.html            ← beranda (jenjang › kelas › mapel) dan halaman kursus (?kelas=…&mapel=…)
├── bab.html              ← halaman bab: daftar pelajaran di kiri, isi di tengah (?bab=…&p=…)
├── dukung.html           ← cara mendukung Nalarin lewat donasi (trakteer.id/nalarin-edu)
├── css/learn.css         ← tampilan situs (warna sama dengan Nalarin Kuis, warna per mapel)
├── css/sim.css           ← tampilan bersama untuk simulasi
├── js/umum.js            ← tema, ikon, tautan, pemuat katalog
├── js/beranda.js         ← beranda, pencarian, halaman kursus
├── js/bab.js             ← halaman bab dan semua jenis blok
├── js/sim.js             ← perkakas simulasi (bidang koordinat, panah, titik geser)
├── assets/               ← logo Nalarin
├── katalog.json          ← daftar semua bab (dibuat otomatis)
├── buat-katalog.py       ← pembuat katalog.json
├── buku.json             ← tautan PDF buku resmi untuk tombol unduh di halaman bab
├── scripts/validate_content.py ← pemeriksaan struktur materi dan aset
├── materi/               ← isi materi, folder sama persis dengan Kuis/
│   └── Kelas11/Fisika/01 Vektor/
│       ├── bab.json      ← isi bab
│       ├── gambar/       ← gambar bab
│       └── sim/          ← simulasi HTML bab
└── Kuis/                 ← Nalarin Kuis (aplikasi terpisah, repositori git sendiri)
```

## Bab materi = bab kuis

Setiap folder kuis di `Kuis/` menjadi satu bab dengan folder yang **sama** di `materi/`:

```
Kuis/Kelas11/Fisika/01 Vektor/soal.json   →   materi/Kelas11/Fisika/01 Vektor/bab.json
```

Setelah menambah atau mengganti kuis:

```bash
python3 Kuis/buat-daftar.py   # perbarui daftar kuis
python3 buat-katalog.py       # samakan bab materi dan tulis katalog.json
```

`buat-katalog.py` membuat `bab.json` berisi contoh (status `"draf"`) untuk kuis yang belum punya materi. Bab draf memiliki pemberitahuan "Materi masih draf". Skrip juga memeriksa jenis blok, file gambar dan simulasi yang dirujuk, kunci jawaban cek pemahaman, serta folder materi yang kuisnya sudah tidak ada.

Bab unggulan di beranda diatur lewat `"unggulan"` di `katalog.json` (bawaan: `Kelas11/Fisika/01 Vektor`).

Sebelum publikasi, jalankan pemeriksaan tambahan:

```bash
python3 scripts/validate_content.py
```

Pemeriksaan ini memvalidasi ID bab dan pelajaran, struktur blok, kunci jawaban, ID video, serta keberadaan aset. Peringatan perlu ditinjau; skrip tidak dapat menggantikan review akademik atas kebenaran materi.

## Buku resmi

Setiap halaman bab Kelas 7–12 punya tombol **Unduh buku resmi** yang membuka PDF di server Kemendikdasmen ([SIBI](https://buku.kemendikdasmen.go.id)). Tautannya ada di `buku.json`, satu baris per buku Kelas 7–12, dan dicocokkan dengan kelas dan mapel bab. Bab TKA tidak memakai tombol ini.

Buku tidak boleh disebarluaskan, jadi situs hanya menautkan ke sumber resminya. PDF di `_Source/` adalah arsip di komputer sendiri dan tidak ikut git. Kalau tautan resmi berubah, cukup perbarui `buku.json`. `scripts/validate_content.py` gagal bila ada bab Kelas 7–12 yang bukunya belum terdaftar.

## Format `bab.json`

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
| `lessons[].id` | dipakai di alamat (`bab.html?bab=…&p=komponen-vektor`), harus unik |
| `lessons[].kind` | ikon pelajaran: `artikel`, `video`, `simulasi`, atau `latihan` |

### Jenis blok

| `type` | Kolom | Hasil |
|---|---|---|
| `h` | `text`, `level` (2/3) | subjudul |
| `text` | `html` | paragraf, daftar, tabel (HTML bebas) |
| `image` | `src`, `alt`, `caption`, `width` | gambar dari folder bab, misalnya `"gambar/komponen.svg"` |
| `callout` | `variant` (`rumus`, `info`, `tips`, `awas`), `title`, `html` | kotak berwarna |
| `video` | `youtube` (ID video), `title`, `channel`, `start` | video YouTube, baru dimuat (youtube-nocookie) setelah diklik |
| `sim` | `src`, `title`, `height`, `caption` | simulasi HTML dalam bingkai, ada tombol layar penuh |
| `check` | `question`, `options`, `answer`, `hint`, `explanation` | cek pemahaman; siswa mencoba sampai benar |
| `example` | `title`, `question`, `steps` (array), `answer` | contoh soal, langkah dibuka satu per satu |
| `kuis` | `text` | kartu ajakan mengerjakan kuis bab ini |

Kartu kuis otomatis muncul di akhir pelajaran terakhir, dan tombol **Uji pemahaman** selalu ada di daftar pelajaran.

**Rumus** ditulis dengan KaTeX: `\( … \)` di dalam baris, `\[ … \]` di baris sendiri. Di JSON, garis miring terbalik ditulis dua kali: `"\\(A_x = A\\cos\\theta\\)"`.

## Membuat simulasi

Satu simulasi = satu file HTML di `sim/` milik bab. Muat perkakas bersama (lima tingkat ke atas dari `materi/Kelas/Mapel/Bab/sim/`):

```html
<link rel="stylesheet" href="../../../../../css/sim.css">
<script src="../../../../../js/sim.js"></script>
```

`sim.js` menyediakan:

- **Tema otomatis**: mengikuti terang/gelap halaman induk.
- **Tinggi otomatis**: bingkai menyesuaikan tinggi isi simulasi.
- `Sim.plane(svg, {xmin, xmax, ymin, ymax, scale})`: bidang koordinat dengan `grid()`, `arrow()`, `arc()`, `handle()`, dan `draggable()`.
- `Sim.fmt(angka)` untuk format angka Indonesia (`2,5`, `−3`).

Contoh lengkap ada di `materi/Kelas11/Fisika/01 Vektor/sim/`: `komponen.html`, `penjumlahan.html`, `misi-drone.html` (permainan), `keseimbangan.html`, dan `perkalian.html`.

## Menjalankan

Browser tidak bisa membaca JSON dari file lokal, jadi jalankan server dari folder ini:

```bash
python3 -m http.server 8000
```

Lalu buka `http://localhost:8000`. Untuk GitHub Pages, unggah seluruh folder termasuk `Kuis/`.

Sebelum publikasi, jalankan pemeriksaan struktur dan audit placeholder materi:

```bash
python3 scripts/validate_content.py
python3 scripts/audit_content.py
```

`audit_content.py` menandai contoh soal, cek pemahaman, dan langkah pembahasan yang tampak generik. Hasilnya adalah daftar kandidat untuk ditinjau manual, bukan penilaian otomatis bahwa materi salah.

Rumus (KaTeX), huruf (Google Fonts), dan video (YouTube) dimuat dari internet. Tanpa koneksi, rumus tampil sebagai teks mentah.
