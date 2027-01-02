---
judul: Relasi dan Cara Menyajikannya
soal: 7
ringkas: Siapa suka jajanan apa? Satu cerita ini bisa digambar dengan panah, dengan titik, atau ditulis sebagai pasangan.
pola: matematika
sampul: gambar/buka-kantin.webp
skrip: fungsi
---
## Teka-teki | Satu cerita, berapa gambar?

![Tiga anak di depan meja kantin berisi donat, apel, es teh, dan semangka](gambar/buka-kantin.webp)

Ani suka donat. Budi suka es teh. Cici belum memilih. Kamu harus mencatatnya untuk belanja, tanpa menulis kalimat panjang.

:::tanya
Bagaimana mencatat siapa menyukai apa supaya sekali lihat langsung jelas?
:::

## Cari polanya | Pasangkan anak dan jajanannya

:::alat jajan Siapa suka apa?
Tekan nama anak, lalu jajanannya. Tekan pasangan yang sama sekali lagi untuk menghapus panahnya.
misi: dua | Buat satu anak menyukai dua jajanan
misi: rebut | Buat satu jajanan disukai ketiga anak
:::

Panah, titik, dan daftar di bawahnya berubah bersamaan, karena ketiganya mencatat hal yang sama.

## Kenapa begitu | Yang penting pasangannya

Aturan yang memasangkan anggota himpunan $A$ dengan anggota himpunan $B$ disebut **relasi** dari $A$ ke $B$. Di cerita tadi, relasinya "suka". Relasi boleh memasangkan satu anggota dengan banyak anggota lain, atau tidak memasangkannya sama sekali.

:::svg gambar/tiga-cara.svg
Relasi "setengah dari", disajikan dengan tiga cara.
:::

## Rumus dan syaratnya | Tiga cara menyajikan

:::definisi Menyajikan relasi dari $A$ ke $B$
- **Diagram panah:** panahnya keluar dari anggota $A$ dan menuju anggota $B$.
- **Diagram Cartesius:** anggota $A$ di sumbu mendatar, anggota $B$ di sumbu tegak, dan setiap pasangan menjadi satu titik.
- **Himpunan pasangan berurutan:** ditulis $(a, b)$, dengan $a$ dari $A$ dan $b$ dari $B$.
:::

Urutannya tidak boleh ditukar. $(2, 4)$ berarti 2 setengah dari 4. Kalau dibalik menjadi $(4, 2)$, artinya 4 setengah dari 2, dan itu salah.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Relasi "kurang dari"
Diketahui $A = \{1, 4, 6\}$ dan $B = \{3, 5\}$. Tulis relasi "kurang dari" dari $A$ ke $B$.
1. Mulai dari 1. Bilangan di $B$ yang lebih besar dari 1 adalah 3 dan 5, jadi ada $(1, 3)$ dan $(1, 5)$.
2. Lanjut ke 4. Yang lebih besar hanya 5, jadi ada $(4, 5)$.
3. Untuk 6 tidak ada. Biarkan tanpa pasangan.
4. Hasilnya $\{(1, 3), (1, 5), (4, 5)\}$.
### Relasi "faktor dari"
Diketahui $P = \{4, 6, 7\}$ dan $Q = \{8, 12, 18\}$. Lengkapi relasi "faktor dari" dari $P$ ke $Q$. Ingat, faktor membagi habis.
1. 4 membagi habis 8 dan [[12]].
2. 6 membagi habis 12 dan [[18]].
3. 7 tidak membagi habis satu pun. Banyak pasangannya [[4]].
### Hitung pasangannya
Diketahui $K = \{1, 2, 3\}$ dan $L = \{2, 3, 4\}$. Berapa banyak pasangan pada relasi "kurang dari" dari $K$ ke $L$?
jawab: 6
satuan: pasangan
keliru: 9 | Itu semua pasangan yang mungkin. Pasangan seperti $(2, 2)$ dan $(3, 2)$ tidak memenuhi "kurang dari".
keliru: 3 | Satu anggota boleh punya lebih dari satu pasangan. Periksa lagi bilangan 1.
keliru: 8 | $(2, 2)$ dan $(3, 3)$ tidak ikut, karena 2 tidak kurang dari 2.
bahas: Dari 1 ada tiga pasangan, dari 2 ada dua, dan dari 3 ada satu. Jumlahnya $3 + 2 + 1 = 6$.
:::

:::info Catatan buku
Di cerita halaman 149, dua anak memesan rawon dan rujak cingur. Di halaman 150, pasangan berurutan kedua anak itu ditulis dengan soto dan bakso. Kalau mengikuti ceritanya, yang benar rawon dan rujak cingur.
:::

## Jebakan umum | Arah dan anggota yang terlewat

:::jebakan
### Urutan pasangan terbalik
salah: 3 kurang dari 5 ditulis $(5, 3)$
benar: 3 kurang dari 5 ditulis $(3, 5)$
Anggota himpunan asal selalu ditulis lebih dulu.
### Berhenti di pasangan pertama
salah: 1 hanya dipasangkan dengan 3
benar: 1 dipasangkan dengan 3 dan 5
Periksa setiap anggota $B$ sampai habis.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $A = \{3, 4, 5\}$ dan $B = \{6, 8, 9\}$. Relasi "setengah dari" dari $A$ ke $B$ adalah …

- [ ] $\{(6, 3), (8, 4)\}$
- [x] $\{(3, 6), (4, 8)\}$
- [ ] $\{(3, 6), (4, 8), (5, 9)\}$
- [ ] $\{(3, 9), (4, 8)\}$

Petunjuk: Kalikan setiap anggota $A$ dengan 2, lalu cari hasilnya di $B$.
Pembahasan: $3 \times 2 = 6$ dan $4 \times 2 = 8$ ada di $B$. $5 \times 2 = 10$ tidak ada, jadi 5 tidak punya pasangan. Pilihan pertama urutannya terbalik.
:::

:::cek
Di diagram Cartesius relasi dari $A$ ke $B$, ada dua titik di atas anggota $a$ yang sama. Artinya …

- [ ] gambarnya pasti salah
- [ ] $a$ tidak punya pasangan
- [ ] dua anggota $A$ punya pasangan yang sama
- [x] $a$ punya dua pasangan di $B$

Petunjuk: Anggota $A$ ada di sumbu mendatar. Titik di atas $a$ menunjukkan pasangannya.
Pembahasan: Setiap titik mewakili satu pasangan. Dua titik di atas $a$ berarti $a$ dipasangkan dengan dua anggota $B$. Itu boleh dalam relasi.
:::

:::cek
Relasi $\{(2, 5), (3, 6), (4, 7)\}$ dari himpunan pertama ke himpunan kedua adalah …

- [x] tiga kurangnya dari
- [ ] tiga lebihnya dari
- [ ] setengah dari
- [ ] faktor dari

Petunjuk: Baca dari kiri: 2 itu apanya 5?
Pembahasan: 2 tiga kurangnya dari 5, 3 tiga kurangnya dari 6, dan 4 tiga kurangnya dari 7.
:::
