# Catatan untuk Claude

Repo ini berisi dua produk: **Nalarin Learn** (materi, `index.html`, `bab.html`, `materi/`) dan **Nalarin Kuis** (`Kuis/`). Jangan menulis "Nalarin Belajar", itu nama lama.

Repo ini publik. Jangan menulis nama orang, nama sekolah, atau data pribadi di mana pun, termasuk di `rencana/`, `bab.md`, dan pesan commit.

## Rencana

- **Baca dulu `rencana/nalarin-learn.md`**: keputusan pemilik, standar pelajaran, dan urutan kerja. Kalau berbeda dengan berkas ini, ikuti rencana.
- Yang sedang dikerjakan: Kelas 7–9 di branch `SMP` (Claude Chat), dan Kelas 10 di branch `SMA` (`rencana/kelas-10.md`, Claude Code di laptop).
- `rencana/kotak-masuk.md` berisi catatan baru dari pemilik. Baca di awal sesi.
- `rencana/semua-mapel.md` berisi susunan halaman untuk setiap kelompok mapel, dari SD sampai SMK.

## Gaya halaman (disetujui pemilik, 23 Desember 2026)

Patokannya 10 halaman di `contoh/`. Cara menulisnya ada di `contoh/README.md`, dan standar lengkapnya di `rencana/nalarin-learn.md` bagian 6.

- **Sedikit teks, banyak ilustrasi:** 100–650 kata per pelajaran, paling banyak 50 kata paragraf berturut-turut, dan minimal 3 gambar, alat, atau latihan.
- **Mencoba dulu, membaca kemudian.** Siswa menebak, menggeser, atau menghitung sebelum ada penjelasan. Penjelasannya pendek dan membahas yang baru saja mereka lihat.
- Urutan bagiannya mengikuti pola mapel. Sains, Matematika, bahasa, dan Ekonomi punya susunan yang berbeda.
- Simulasi dibuat sebaik dan serealistis mungkin: 3D kalau bentuk atau letaknya yang dipelajari, selain itu 2D. Alatnya dipasang di dalam pelajaran dan juga bisa dimainkan di halaman Main simulasi.
- Angka dan cerita sungguhan punya tautan sumber. Gambar, tokoh, dan data rekaan disebut ilustrasi atau contoh.

## Branch jenjang

| Branch | Isi |
|---|---|
| `main` | Yang terbit di situs. Materi baru masuk ke sini hanya setelah diperiksa di laptop |
| `SMP` | Kelas 7–9 dan TKA SMP |
| `SMA` | Kelas 10–12 dan TKA SMA |
| `SD` | Mapel SD |
| `SMK` | Mapel kejuruan, Projek IPAS, dan PKK. Mapel umumnya memakai materi SMA |

SD dan SMK belum punya bab, dan kuisnya harus dibuat dulu di repo Kuis. Jangan dimulai sebelum pemilik meminta.

**Di branch jenjang** (biasanya Claude Code cloud yang dijalankan dari HP; contohnya memakai `SMP`):

1. Mulai dengan `git fetch origin`, `git switch SMP`, dan `git merge origin/main`. Kalau `katalog.json` bentrok, ambil salah satu, lalu jalankan `node scripts/bangun.js`.
2. Selesaikan satu bab sampai lolos semua pemeriksaan sebelum mulai bab berikutnya. Jangan mengubah bab jenjang lain.
3. Commit dan push setiap satu pelajaran selesai, karena komputer cloud bisa hilang sewaktu-waktu. Jangan push ke `main`, dan jangan `--force`.
4. Perubahan `scripts/`, `js/`, dan `css/` ditaruh di commit terpisah dari isi bab.
5. Setelah selesai, perbarui tabel statusnya di `rencana/`, lalu beri pemilik **catatan serah terima** yang siap ditempel: branch dan commit terakhir, bab yang selesai, hasil tiap pemeriksaan, yang perlu dicek di laptop (halaman buku, gambar yang masih pratinjau), dan yang butuh keputusan.

**Di laptop**, saat pemilik meminta branch-nya diperiksa dan di-merge:

1. `git fetch origin`, lalu buka branch-nya di worktree terpisah di luar folder repo. Jangan pindah branch di folder kerja, karena sering dipakai beberapa sesi.
2. Baca `git diff origin/main...origin/SMP`. Pastikan soal kuis, bab jenjang lain, dan alamat pelajaran lama tidak berubah.
3. Jalankan semua pemeriksa. Lihat setiap pelajaran baru di HP dan laptop, tema terang dan gelap, dan mainkan alatnya. Cocokkan yang belum pasti dengan PDF di `_Source/`, dan render ulang gambar yang masih pratinjau.
4. Kekurangan kecil langsung dibetulkan di branch itu. Yang besar dilaporkan ke pemilik sebelum merge.
5. `git merge --no-ff` ke `main`, push, lalu pastikan GitHub Actions lolos dan halamannya terbuka di situs.
6. Samakan branch-nya dengan `git push origin main:SMP`.

## Hubungan dengan repo Kuis

- **Kuis dibuat dan diubah di repo `jhnhp/Kuis`** (di laptop: folder `Kuis` di sebelah repo ini). Folder `Kuis/` di sini salinannya, jadi jangan mengubah soal di sini.
- Yang disalin ke sini **hanya kuis pelajaran sekolah** yang terhubung dengan materi Learn. Kuis lain, misalnya Olimpiade dan UTBK, tetap hanya di repo Kuis.
- Setelah kuisnya berubah di sana, salin berkas yang sama ke `Kuis/` di sini dan jalankan `buat-daftar.py` di kedua tempat.

## Aturan kuis (wajib)

- **Kuis bab: 20 soal.** **Evaluasi Akhir / Simulasi TKA: 40 soal.** Tidak ada 15, 25, atau jumlah lain.
- Komposisi tingkat kesulitan **30% Mudah / 50% Sedang / 20% Sulit**: 6 / 10 / 4 untuk 20 soal, 12 / 20 / 8 untuk 40 soal.
- Kunci jawaban harus merata (A–D, tidak menumpuk di satu huruf). Jawaban hitungan dicek ulang (sympy atau Python), bukan dari ingatan.
- Soal berteks bacaan atau gambar: `passages` di berkas yang sama, tiap soal memakai `"passage": "<id>"`; soal dengan teks yang sama berurutan.
- Sebelum commit, periksa jumlah soal semua kuis:
  `python3 Kuis/buat-daftar.py` lalu pastikan tidak ada kuis yang jumlahnya selain 20 atau 40 di `Kuis/daftar.json`.

## Struktur dan alur kerja

- Satu folder di `Kuis/<Kelas>/<Mapel>/<Bab>/` = satu bab di Learn. Kuis tambahan boleh ditaruh sebagai berkas `.json` lain di folder bab yang sama (tidak membuat bab draf baru). Folder kuis tanpa `materi/<...>/bab.json` akan dibuatkan bab draf oleh `buat-katalog.py`.
- Setelah menambah atau mengubah kuis: `python3 Kuis/buat-daftar.py` lalu `python3 buat-katalog.py`, dan commit `Kuis/daftar.json` serta `katalog.json`.
- Format berkas soal dan cara menambah kuis: lihat `Kuis/README.md`.
- **Materi baru ditulis sebagai naskah `.md` dengan LaTeX**: `bab.md` ditambah satu berkas per pelajaran. Cara menulis, syarat, dan contohnya ada di `README.md` bagian "Menulis materi". Di folder yang punya `bab.md`, `bab.json` dibuat oleh `node scripts/bangun.js`: ubah naskahnya, jangan `bab.json`-nya.
- Kalau hanya mengubah naskah, jangan jalankan `buat-katalog.py`; `bangun.js` sudah memperbarui `katalog.json`. `buat-katalog.py` membuat bab draf berisi teks contoh untuk setiap kuis tanpa materi (sekarang 4 bab Bahasa Indonesia Kelas 7), dan `cek_kualitas.py` langsung gagal.
- Di Windows, `python3` ditulis `python -X utf8`.
- Setiap halaman bab Kelas 7–12 wajib punya tombol **Unduh buku resmi**; bab TKA tidak. Isinya dari `buku.json`; mapel baru harus terdaftar di sana (diperiksa `validate_content.py`).

## Alat bantu (tidak ikut git)

- `_gen/` (generator bab dan kuis, skrip pemeriksa), `_jsons/` (kerangka TKA Pusmendik), dan `_buku/` **tidak pernah di-`git add`**.
- `_Source/` (arsip PDF buku resmi SD–SMA, daftar di `_Source/README.md`) juga tidak pernah di-`git add` atau diunggah: buku tidak boleh disebarluaskan. Situs hanya menautkan ke PDF di server resmi.
- Generator ada di `_gen/gen/` (satu berkas per bab; pustaka bersama `lib.py`, kelas `Quiz`). Jalankan dengan `python3`.
- Pemeriksa: `_gen/cekbab.sh`, `_gen/jserr.sh`, `_gen/kuis.sh`.

## Pemeriksaan kualitas materi (wajib sebelum commit)

- Jalankan `node scripts/bangun.js`, lalu `python3 scripts/validate_content.py`, `python3 scripts/cek_kualitas.py`, dan `python3 scripts/cek_hitungan.py`; semuanya harus lolos (juga dijalankan GitHub Actions di setiap PR dan setiap push ke `main` dan branch jenjang). Setelah mengubah `scripts/markdown.js`, jalankan juga `node scripts/uji_markdown.js`. Pemeriksaan "nol" (card tanpa `html`, card/contoh/cek duplikat, rumus gagal KaTeX, karakter kontrol, pembatas rumus) harus kosong; angka lain tidak boleh naik dari `scripts/baseline-kualitas.json`. Setelah memperbaiki masalah lama, jalankan `python3 scripts/cek_kualitas.py --perbarui-baseline` dan commit baseline-nya.
- Lihat hasilnya dengan `node scripts/bangun.js --lihat` di lebar HP dan laptop, tema terang dan gelap, dan coba setiap simulasi. Pemeriksa tidak tahu apakah tampilannya enak dilihat.
- Setelah mengubah `contoh/`, jalankan `node buat.js` dan `node uji/cek.js` dari folder itu.
- Jangan menyalin card, contoh, atau cek yang sama ke banyak pelajaran; tiap pelajaran menulis isinya sendiri.
- Hindari `$` sebagai lambang mata uang (KaTeX membacanya sebagai pembuka rumus); tulis "dolar AS" atau "USD".
- Kunci cek pemahaman harus merata A–D per bab. Sapaan ke siswa memakai "kamu".

Khusus bab lama yang belum punya `bab.md`:

- Tulis dan ubah `bab.json` lewat Python (`json.load`, lalu `json.dump(..., ensure_ascii=False, indent=2)`), jangan lewat heredoc shell atau JSON yang diketik tangan: `$n` hilang di shell, dan `\t`, `\n`, `\f` di rumus LaTeX berubah menjadi karakter kontrol.
- Callout wajib memakai field `html`; renderer tidak membaca `body` atau `content`.
- Setelah mengubah isi pelajaran, jalankan `python3 scripts/rapikan_materi.py meta` (jenis dan durasi mengikuti isi) dan `python3 buat-katalog.py`. Untuk cek pemahaman baru, `rapikan_materi.py kunci` meratakan kunci per bab; setelah memindah contoh, `rapikan_materi.py judul-contoh` merapikan nomor judulnya.

## Gaya materi

- Di bab lama, card Konteks berjudul "Penerapan Konsep di Dunia Nyata: <topik>" (bukan "Misteri di Kehidupan Nyata") dan wajib memakai `"variant": "konteks"`; card Sejarah, Definisi, dan Rumus juga wajib punya `variant`.
- Tanpa video (pemilik akan menambah sendiri). Kesalahan di buku sumber diperbaiki di pelajaran dengan callout "Catatan buku".
- Contoh di pelajaran tidak boleh sama dengan soal di Evaluasi Akhir bab-bab sebelumnya. Contoh dan cek juga tidak boleh sama dengan soal kuis babnya sendiri.
- Tulis dengan kata sendiri, jangan menyalin kalimat buku. Sumber buku, kekeliruan buku (halaman dan pembetulannya), dan sumber angka di luar buku dicatat di `bab.md`.
- Satuan di luar rumus (`$a = 3$ m/s²`), kecuali satuannya ikut dihitung.
- Gambar SVG dan simulasi dirancang selebar 360 satuan supaya terbaca di HP: huruf minimal 12 di gambar (kecuali pangkat dan indeks) dan 13 di simulasi. Di IPA dan Fisika, arti warnanya tetap: biru gaya atau lintasan utama, jingga gaya lawan atau perpindahan, hijau kecepatan atau percepatan, ungu resultan.
