---
judul: Satu-Satu dan Pada
soal: 5, 13 | 4 | 5
ringkas: Fungsi hanya bisa dibalik kalau setiap keluaran punya tepat satu masukan asal.
pola: matematika
sampul: gambar/rak-helm.webp
skrip: komposisi
---

## Teka-teki | Helm nomor dua

![Rak dengan enam petak: dua helm, biru dan hijau, sama-sama berkartu nomor 2, dan petak nomor 5 kosong](gambar/rak-helm.webp)

Pengunjung menitipkan helm dan membawa kartu bernomor sama dengan kartu di raknya.

:::tebak kartu-helm
Seseorang mengembalikan kartu nomor 2. Helm mana yang harus diberikan?
- Helm biru
- Helm hijau
- * Tidak bisa ditentukan
terbukti: Dua helm memakai nomor 2, jadi jalan baliknya bercabang.
meleset: Helm biru dan helm hijau sama-sama bernomor 2. Dari nomornya saja, asalnya tidak bisa ditentukan.
:::

## Cari polanya | Atur helmnya

:::alat helm Empat helm, beberapa petak
Ketuk helm untuk memindahkannya ke petak berikutnya. Pilih juga banyak petaknya.
misi: satu | Dengan 5 petak, buat semua helm punya petak sendiri
misi: pada | Dengan 3 petak, isi semua petaknya
misi: dua | Buat semua helm punya petak sendiri, dan tidak ada petak kosong
:::

## Kenapa begitu | Jalan pulang

Fungsi invers berjalan dari keluaran kembali ke masukannya. Ada dua hal yang menghalanginya: keluaran yang dipakai dua masukan, dan tempat yang tidak punya asal.

:::svg gambar/tiga-jenis.svg
Titik biru adalah domain, titik jingga adalah kodomain. Hanya diagram kanan yang anak panahnya bisa dibalik menjadi fungsi.
:::

## Rumus dan syaratnya | Syarat punya invers

:::definisi Tiga jenis fungsi
- **Injektif** (satu-satu): masukan yang berbeda memberi keluaran yang berbeda.
- **Surjektif** (pada): setiap anggota kodomain mendapat pasangan, jadi range sama dengan kodomain.
- **Bijektif**: injektif dan surjektif sekaligus. Namanya juga korespondensi satu-satu.

Fungsi $f$ punya **fungsi invers** $f^{-1}$ hanya kalau $f$ bijektif.
:::

:::info Catatan buku
Halaman 111, Gambar 2.26: diagram tengahnya diberi nama "bukan surjektif", padahal ketiga anggota kanannya mendapat pasangan. Diagram itu bijektif. Himpunan kanannya juga bukan range, melainkan kodomain.
:::

## Contoh bertahap | Daftar dulu keluarannya

:::bertahap
### Injektif atau surjektif?
Fungsi $f(x) = x^2$ memetakan $\{-1, 0, 1, 2\}$ ke $\{0, 1, 4\}$.
1. Keluarannya berturut-turut 1, 0, 1, dan 4.
2. Angka 1 muncul dua kali, jadi $f$ tidak injektif.
3. Angka 0, 1, dan 4 semuanya muncul, jadi $f$ surjektif.
### Memilih kodomain
Fungsi $f(x) = x^2 + 1$ memetakan $\{0, 1, 2, 3\}$ ke himpunan $B$. Isi $B$ supaya $f$ bijektif.
1. $f(0) = 1$ dan $f(1) =$ [[2]].
2. $f(2) =$ [[5]] dan $f(3) =$ [[10]].
3. Tidak ada keluaran yang kembar, jadi $B$ harus berisi tepat [[4]] anggota.
### Keluaran yang kembar
Fungsi $f(x) = (x - 3)^2$ punya domain $\{1, 2, 3, 4, 5\}$ dan bersifat surjektif. Berapa banyak anggota kodomainnya?
jawab: 3
keliru: 5 | Beberapa masukan memberi keluaran yang sama. Hitung yang berbeda saja.
keliru: 4 | Hitung satu per satu, termasuk $f(3) = 0$.
bahas: Keluarannya 4, 1, 0, 1, dan 4. Yang berbeda hanya 0, 1, dan 4, jadi kodomainnya berisi 3 anggota.
:::

## Jebakan umum | Fungsi dan injektif

:::jebakan
### Dua masukan, satu keluaran
salah: $f(-2) = f(2)$, jadi $f$ bukan fungsi
benar: $f$ tetap fungsi, hanya tidak injektif
Yang dilarang untuk sebuah fungsi adalah satu masukan dengan dua keluaran.
### Kodomain dikira range
salah: Kodomainnya semua bilangan real, jadi rangenya juga semua bilangan real
benar: Range hanya berisi keluaran yang benar-benar muncul
Range $f(x) = x^2$ adalah $y \geq 0$. Dengan kodomain semua bilangan real, $f$ tidak surjektif.
:::

## Cek | Uji pemahamanmu

:::cek
Fungsi dari $\{1, 2, 3, 4\}$ ke $\{p, q\}$ mempunyai $f(1) = p$, $f(2) = q$, $f(3) = q$, dan $f(4) = p$. Fungsi ini …

- [ ] injektif saja
- [x] surjektif saja
- [ ] bijektif
- [ ] tidak injektif dan tidak surjektif

Petunjuk: Periksa dua hal: adakah keluaran kembar, dan adakah anggota kanan yang kosong?
Pembahasan: $p$ dan $q$ sama-sama mendapat pasangan, jadi surjektif. Keduanya dipakai dua masukan, jadi tidak injektif.
:::

:::cek
Kelas berisi 30 siswa dengan nomor absen 1 sampai 30. Pemetaan mana yang bijektif?

- [ ] siswa ke tanggal lahirnya
- [ ] siswa ke tinggi badannya
- [x] siswa ke nomor absennya
- [ ] siswa ke wali kelasnya

Petunjuk: Dari keluarannya, bisakah kamu selalu menemukan tepat satu siswa?
Pembahasan: Setiap nomor dari 1 sampai 30 dimiliki tepat satu siswa. Tanggal lahir dan tinggi badan bisa sama, dan wali kelasnya hanya satu orang.
:::

:::cek
Fungsi $f(x) = x^2$ menjadi bijektif kalau domain dan kodomainnya …

- [ ] semua bilangan real ke semua bilangan real
- [ ] semua bilangan real ke $y \geq 0$
- [ ] $x \geq 0$ ke semua bilangan real
- [x] $x \geq 0$ ke $y \geq 0$

Petunjuk: Hilangkan dulu keluaran kembar, lalu buang anggota kodomain yang kosong.
Pembahasan: Dengan $x \geq 0$, tidak ada lagi keluaran kembar. Dengan kodomain $y \geq 0$, tidak ada lagi yang kosong.
:::
