---
judul: Korespondensi Satu-satu
soal: 5, 6, 16
ringkas: Tiga kunci, tiga loker, dan tidak boleh berebut. Ada berapa cara membaginya?
pola: matematika
sampul: gambar/buka-loker.webp
skrip: fungsi
---
## Teka-teki | Tiga kunci untuk tiga loker

![Tiga loker A, B, dan C serta kunci biru, jingga, dan hijau di bangku](gambar/buka-loker.webp)

Setiap kunci harus masuk ke satu loker, dan setiap loker hanya menerima satu kunci.

:::tebak cara
Ada berapa cara memasangkan 3 kunci dengan 3 loker?
- 3
- * 6
- 9
- 27
terbukti: Buktikan dengan menemukan keenamnya di alat.
meleset: Jawabannya 6. Coba temukan semuanya di alat.
:::

## Cari polanya | Temukan semua cara

:::alat loker Pasangkan kunci dan loker
Tekan kunci, lalu lokernya. Setelah penuh, kosongkan dan cari cara lain.
misi: dua | Temukan semua cara untuk 2 kunci
misi: tiga | Temukan keenam cara untuk 3 kunci
:::

## Kenapa begitu | Pilihannya terus berkurang

Kunci pertama bebas memilih 3 loker. Kunci kedua tinggal punya 2 pilihan, dan kunci terakhir hanya 1. Banyak caranya $3 \times 2 \times 1 = 6$.

:::svg gambar/pohon-pilihan.svg
Setiap jalur dari kiri ke kanan adalah satu cara.
:::

Fungsi yang pasangannya tidak berebut dan tidak ada yang tersisa seperti ini disebut **korespondensi satu-satu**.

:::svg gambar/satu-satu.svg
Semua anggota di kedua sisi punya tepat satu pasangan.
:::

## Rumus dan syaratnya | Kedua sisi habis berpasangan

:::definisi Korespondensi satu-satu antara $A$ dan $B$
Setiap anggota $A$ berpasangan dengan tepat satu anggota $B$, **dan** setiap anggota $B$ berpasangan dengan tepat satu anggota $A$.
:::

Ini hanya mungkin kalau $n(A) = n(B)$.

:::rumus Banyak korespondensi satu-satu
Kalau kedua himpunan punya $n$ anggota, banyak caranya
$$n! = n \times (n - 1) \times \dots \times 2 \times 1$$

$n!$ dibaca "$n$ faktorial".
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Periksa dua sisi
Diketahui $A = \{1, 2, 3\}$ dan $B = \{p, q, r\}$. Apakah $\{(1, q), (2, p), (3, q)\}$ korespondensi satu-satu?
1. Setiap anggota $A$ muncul sekali, jadi ini fungsi.
2. Periksa $B$: $q$ terpakai dua kali, sedangkan $r$ tidak terpakai.
3. Jadi ini fungsi, tetapi bukan korespondensi satu-satu.
### Fungsi biasa dan korespondensi
Himpunan $C$ dan $D$ masing-masing punya 3 anggota. Bandingkan banyak fungsinya dengan banyak korespondensi satu-satunya.
1. Fungsi: setiap anggota $C$ bebas memilih, jadi $3 \times 3 \times 3 =$ [[27]].
2. Korespondensi satu-satu: pilihannya berkurang, jadi $3 \times 2 \times 1 =$ [[6]].
3. Fungsi yang bukan korespondensi satu-satu ada $27 - 6 =$ [[21]].
### Giliranmu
Enam siswa duduk di enam kursi bernomor, satu kursi untuk satu siswa. Berapa banyak cara duduknya?
jawab: 720
satuan: cara
keliru: 36 | Itu $6 \times 6$. Setelah siswa pertama duduk, pilihan siswa kedua tinggal 5.
keliru: 46656 | Itu $6^6$, yang membolehkan satu kursi dipakai beberapa siswa.
keliru: 21 | Pilihannya dikalikan, bukan dijumlahkan.
bahas: $6! = 6 \times 5 \times 4 \times 3 \times 2 \times 1 = 720$.
:::

:::info Catatan buku
Halaman 192 menghitung banyak anggota dua himpunan berisi 4 anggota sebagai 3. Halaman itu juga menyimpulkan bahwa banyak anggota yang sama sudah berarti korespondensi satu-satu. Sebenarnya itu baru syarat supaya korespondensi satu-satu **bisa** dibuat. Pasangannya tetap harus diperiksa.
:::

## Jebakan umum | Syarat yang tertukar

:::jebakan
### Banyak anggota sama, lalu berhenti memeriksa
salah: $n(A) = n(B)$, jadi setiap fungsi dari $A$ ke $B$ korespondensi satu-satu
benar: $n(A) = n(B)$, lalu periksa pasangannya
Contoh pertama tadi punya $n(A) = n(B) = 3$, tetapi $q$ dipakai dua kali.
### Pangkat dan faktorial tertukar
salah: 3 anggota dan 3 anggota punya $3^3$ korespondensi satu-satu
benar: 3 anggota dan 3 anggota punya $3!$ korespondensi satu-satu
Pangkat dipakai kalau pilihannya boleh berulang.
:::

## Cek | Uji pemahamanmu

:::cek
Pasangan mana yang merupakan korespondensi satu-satu dari $\{2, 4, 6\}$ ke $\{1, 3, 5\}$?

- [ ] $\{(2, 1), (4, 3), (6, 3)\}$
- [ ] $\{(2, 5), (4, 1)\}$
- [x] $\{(2, 5), (4, 1), (6, 3)\}$
- [ ] $\{(2, 1), (2, 3), (4, 5), (6, 5)\}$

Petunjuk: Keenam bilangan harus muncul tepat satu kali.
Pembahasan: Pada pilihan pertama 3 dipakai dua kali dan 5 tersisa. Pilihan kedua melupakan 6 dan 3. Pilihan terakhir memberi 2 dua pasangan.
:::

:::cek
$P$ punya 3 anggota dan $Q$ punya 7 anggota. Banyak korespondensi satu-satu dari $P$ ke $Q$ adalah …

- [ ] $6$
- [x] $0$
- [ ] $21$
- [ ] $343$

Petunjuk: Apakah semua anggota $Q$ bisa kebagian pasangan?
Pembahasan: $P$ hanya punya 3 anggota, jadi paling sedikit 4 anggota $Q$ tidak kebagian. Korespondensi satu-satu tidak bisa dibuat. $343 = 7^3$ adalah banyak semua fungsinya.
:::

:::cek
Banyak korespondensi satu-satu dari $K$ ke $L$ adalah 720. Berapa anggota $K$?

- [ ] $5$
- [ ] $7$
- [ ] $360$
- [x] $6$

Petunjuk: Kalikan $1 \times 2 \times 3 \times \dots$ sampai hasilnya 720.
Pembahasan: $1 \times 2 \times 3 \times 4 \times 5 \times 6 = 720$, jadi $K$ dan $L$ masing-masing punya 6 anggota.
:::
