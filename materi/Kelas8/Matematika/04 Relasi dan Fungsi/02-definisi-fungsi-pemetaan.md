---
judul: Kapan Relasi Menjadi Fungsi
soal: 1, 11, 13
ringkas: Tombol yang sama kadang mengeluarkan teh, kadang susu. Mesin seperti itu tidak bisa dipercaya, dan matematika punya nama untuk mesin yang bisa.
pola: matematika
sampul: gambar/buka-mesin.webp
skrip: fungsi
---
## Teka-teki | Mesin mana yang rusak?

![Seorang anak di depan tiga mesin minuman berwarna biru](gambar/buka-mesin.webp)

Tiga mesin minuman berjajar. Mesin yang baik selalu memberi minuman yang sama setiap kali tombol yang sama ditekan.

:::tebak kembar
Di sebuah mesin, tombol A dan tombol C sama-sama mengeluarkan teh. Apakah mesin itu rusak?
- Ya, setiap tombol harus berbeda
- * Tidak, setiap tombol tetap punya satu hasil
terbukti: Yang jadi masalah adalah satu tombol dengan dua hasil, bukan dua tombol dengan hasil sama.
meleset: Mesinnya baik. Menekan A selalu memberi teh, menekan C juga selalu memberi teh. Tidak ada yang membingungkan.
:::

## Cari polanya | Tekan setiap tombol dua kali

:::alat mesin-minuman Uji ketiga mesin
Tekan tombolnya beberapa kali, lalu lihat catatan di bawah mesin.
misi: fungsi | Buktikan mesin mana yang baik dengan menekan setiap tombolnya dua kali
misi: dua | Temukan tombol yang mengeluarkan dua minuman berbeda
misi: nol | Temukan tombol yang tidak mengeluarkan apa pun
:::

## Kenapa begitu | Setiap masukan harus punya satu jawaban

Mesin 1 bisa ditebak: tahu tombolnya, tahu minumannya. Relasi seperti itu disebut **fungsi** atau **pemetaan**. Mesin 2 dan 3 gagal dengan cara yang berbeda.

:::svg gambar/fungsi-bukan.svg
Yang diperiksa selalu himpunan asalnya, di sebelah kiri.
:::

## Rumus dan syaratnya | Dua syarat fungsi

:::definisi Fungsi dari $A$ ke $B$
Relasi yang memasangkan **setiap** anggota $A$ dengan **tepat satu** anggota $B$.
:::

Syaratnya hanya untuk $A$. Anggota $B$ bebas: boleh dipakai berkali-kali, boleh juga tidak dipakai.

:::sim sim/diagram-panah.html 480 Rusak dan perbaiki fungsinya
Hapus satu panah, atau tambahkan panah kedua dari anggota yang sama. Lihat kapan relasinya berhenti menjadi fungsi.
:::

Kalau $A$ punya 2 anggota dan $B$ punya 3 anggota, setiap anggota $A$ punya 3 pilihan. Banyak fungsinya $3 \times 3 = 3^2 = 9$.

:::rumus Banyak fungsi dari $A$ ke $B$
$$n(B)^{\,n(A)}$$

$n(A)$ dan $n(B)$ adalah banyak anggota $A$ dan $B$.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Periksa pasangannya
Diketahui $A = \{1, 2, 3\}$. Apakah $\{(1, p), (2, q), (3, q)\}$ fungsi dari $A$?
1. Lihat angka pertama setiap pasangan: 1, 2, 3.
2. Semua anggota $A$ muncul, jadi tidak ada yang tertinggal.
3. Tidak ada yang muncul dua kali, jadi masing-masing punya satu pasangan.
4. Relasi ini fungsi. Huruf $q$ yang terpakai dua kali tidak menjadi masalah.
### Banyak fungsi
Sebuah mesin punya 4 tombol. Setiap tombol diisi teh atau susu. Berapa cara mengisinya?
1. Setiap tombol punya [[2]] pilihan.
2. Ada [[4]] tombol, jadi pilihan itu dikalikan sebanyak tombolnya.
3. $2 \times 2 \times 2 \times 2 =$ [[16]] cara.
### Giliranmu
$P$ punya 2 anggota dan $Q$ punya 5 anggota. Berapa banyak fungsi yang mungkin dari $P$ ke $Q$?
jawab: 25
keliru: 10 | Pilihannya dikalikan berulang, bukan $2 \times 5$.
keliru: 32 | Itu $2^5$, banyak fungsi dari $Q$ ke $P$. Yang memilih adalah anggota $P$.
keliru: 7 | Banyak anggotanya tidak dijumlahkan.
bahas: Setiap anggota $P$ punya 5 pilihan, jadi $5 \times 5 = 5^2 = 25$.
:::

:::info Catatan buku
- Contoh di halaman 167 menyebut anggota $S = \{1, 2, 3, 4, 5, 6\}$ yang tidak berpasangan adalah 6 dan 7. Bilangan 7 bukan anggota $S$. Yang tidak berpasangan adalah 5 dan 6.
- Halaman 173 menyebut $\{(p, m), (q, t)\}$ sebagai fungsi ke $\{k, l, m, n\}$. Huruf $t$ tidak ada di himpunan itu, jadi pasangannya tidak sah.
:::

## Jebakan umum | Salah melihat sisi

:::jebakan
### Memeriksa himpunan yang salah
salah: Bukan fungsi, karena ada anggota $B$ yang tidak dipakai
benar: Anggota $B$ boleh tidak dipakai
Yang wajib terpakai semua hanya anggota $A$.
### Mengira hasilnya tidak boleh sama
salah: $\{(1, p), (2, p)\}$ bukan fungsi dari $\{1, 2\}$
benar: $\{(1, p), (2, p)\}$ fungsi
Yang dilarang adalah satu masukan dengan dua hasil, misalnya $(1, p)$ dan $(1, q)$.
:::

## Cek | Uji pemahamanmu

:::cek
Relasi mana yang pasti fungsi?

- [x] Siswa ke tanggal lahirnya
- [ ] Siswa ke makanan yang ia suka
- [ ] Tanggal ke siswa yang lahir pada tanggal itu
- [ ] Siswa ke nama adiknya

Petunjuk: Cari relasi yang setiap anggota asalnya punya tepat satu pasangan.
Pembahasan: Setiap siswa punya tepat satu tanggal lahir. Makanan kesukaan dan adik bisa lebih dari satu atau tidak ada. Satu tanggal bisa dimiliki beberapa siswa, atau tidak ada sama sekali.
:::

:::cek
Diketahui $A = \{r, s, t\}$ dan $B = \{4, 5\}$. Manakah yang merupakan fungsi dari $A$ ke $B$?

- [ ] $\{(r, 4), (s, 5)\}$
- [ ] $\{(r, 4), (r, 5), (s, 4), (t, 5)\}$
- [x] $\{(r, 5), (s, 5), (t, 4)\}$
- [ ] $\{(4, r), (5, s)\}$

Petunjuk: Huruf $r$, $s$, dan $t$ harus muncul masing-masing satu kali di depan.
Pembahasan: Pilihan pertama melupakan $t$. Pilihan kedua memberi $r$ dua pasangan. Pilihan terakhir arahnya dari $B$ ke $A$.
:::

:::cek
Untuk fungsi dari $A = \{1, 2, 3\}$ ke $B = \{5, 6, 7, 8\}$, pernyataan yang pasti benar adalah …

- [ ] setiap anggota $B$ punya pasangan
- [x] setiap anggota $A$ punya tepat satu pasangan
- [ ] dua anggota $A$ tidak boleh punya pasangan yang sama
- [ ] $A$ dan $B$ harus sama banyak anggotanya

Petunjuk: Syarat fungsi hanya mengatur himpunan asalnya.
Pembahasan: Setiap anggota $A$ dipasangkan dengan tepat satu anggota $B$. Anggota $B$ boleh dipakai dua kali atau tidak dipakai.
:::
