---
judul: Sifat-Sifat Logaritma
soal: 12, 13
ringkas: Dua mistar kayu bisa mengalikan bilangan hanya dengan digeser. Rahasianya, logaritma mengubah kali menjadi tambah.
pola: matematika
sampul: gambar/mistar-hitung.webp
skrip: pangkat
lama: persamaan-logaritma
---

## Teka-teki | Mistar yang bisa mengalikan

![Mistar hitung kayu dengan lidah yang digeser dan garis merah penunjuk](gambar/mistar-hitung.webp)

Sebelum ada kalkulator, insinyur mengalikan dengan menggeser mistar seperti ini. Perhatikan jarak angkanya: dari 1 ke 2 sama lebar dengan dari 2 ke 4, dan dari 4 ke 8.

:::tanya
Bagaimana menggeser mistar bisa menghasilkan perkalian?
:::

## Cari polanya | Jumlahkan panjangnya

:::alat mistar Geser lidahnya
Hasil kalinya dibaca di skala bawah, tepat di garis merah.
misi: enam | Hitung $2 \times 3$ dengan mistar
misi: sepuluh | Hitung $2,5 \times 4$ dengan mistar
misi: bagi | Hitung $9 : 3$: geser ke 3, lalu cari angka yang garisnya jatuh di 9
:::

Jarak setiap angka dari ujung kiri adalah logaritmanya. Menyambung dua jarak berarti menjumlahkan logaritma, dan hasilnya jatuh di perkaliannya.

## Kenapa begitu | Karena logaritma adalah pangkat

Misalkan ${}^a\!\log b = m$ dan ${}^a\!\log c = n$. Artinya $b = a^m$ dan $c = a^n$, jadi $bc = a^{m+n}$. Pangkat untuk $bc$ adalah $m + n$.

## Rumus dan syaratnya | Kali, bagi, pangkat

:::rumus Sifat logaritma
$${}^a\!\log (bc) = {}^a\!\log b + {}^a\!\log c$$
$${}^a\!\log \frac bc = {}^a\!\log b - {}^a\!\log c$$
$${}^a\!\log b^n = n \times {}^a\!\log b$$

Basisnya harus sama, dan semua numerusnya positif. Selain itu, ${}^a\!\log a = 1$ dan ${}^a\!\log 1 = 0$.
:::

## Contoh bertahap | Gabungkan atau pecahkan

:::bertahap
### Digabung
Hitung ${}^3\!\log 54 - {}^3\!\log 6 + {}^3\!\log 3$.
1. Kurang menjadi bagi, tambah menjadi kali: ${}^3\!\log \frac{54 \times 3}{6}$.
2. $\frac{162}{6} = 27$.
3. ${}^3\!\log 27 = 3$.
### Dipecah
Diketahui $\log 2 \approx 0,301$ dan $\log 3 \approx 0,477$. Hitung $\log 18$.
1. $18 = 2 \times 3^2$, jadi $\log 18 = \log 2 + 2 \log 3$.
2. $2 \log 3 \approx$ [[0,954]].
3. Jadi $\log 18 \approx$ [[1,255]].
### Mencari numerusnya
Selesaikan ${}^2\!\log x + {}^2\!\log 5 = {}^2\!\log 40$.
jawab: 8
keliru: 35 | Logaritma dijumlahkan berarti numerusnya dikali: $5x = 40$.
keliru: 200 | $5x = 40$, jadi $x$ dibagi, bukan dikali.
bahas: ${}^2\!\log 5x = {}^2\!\log 40$, jadi $5x = 40$ dan $x = 8$. Numerusnya positif, jadi boleh.
:::

:::cerita
### 1614 · Hobi yang menghemat waktu
gambar: gambar/meja-napier.webp Buku berisi kolom angka terbuka di meja, dengan lilin dan pena bulu
John Napier belajar matematika sebagai hobi. Ia kesal karena mengalikan bilangan besar sangat lama, jadi ia menyusun tabel logaritma: cari dua angka di tabel, jumlahkan, lalu baca hasil kalinya.
### 1615 · Perjalanan empat hari
gambar: gambar/surat-briggs.webp Surat bertulis tangan dengan segel lilin merah, pena bulu, dan jam pasir
Henry Briggs begitu kagum sampai pergi dari London ke Edinburgh untuk bertemu Napier. Mereka sepakat memakai basis 10 dengan $\log 1 = 0$, seperti yang kita pakai sekarang.
### 1632 · Dari tabel ke mistar
gambar: gambar/dua-mistar.webp Dua mistar kuning gading berskala logaritma yang disandingkan di meja
William Oughtred menempelkan dua mistar berskala logaritma. Angkanya tidak perlu dijumlahkan lagi, cukup digeser.
### Sumber
Sumber: MacTutor, Universitas St Andrews, tentang [Napier](https://mathshistory.st-andrews.ac.uk/Biographies/Napier/), [Briggs](https://mathshistory.st-andrews.ac.uk/Biographies/Briggs/), dan [Oughtred](https://mathshistory.st-andrews.ac.uk/Biographies/Oughtred/).
:::

## Jebakan umum | Sifat yang tidak ada

:::jebakan
### Memecah penjumlahan
salah: $\log (2 + 3) = \log 2 + \log 3$
benar: $\log (2 \times 3) = \log 2 + \log 3$
### Pembagian dua logaritma
salah: $\frac{\log 8}{\log 2} = \log 4$
benar: $\log \frac82 = \log 8 - \log 2$
:::

## Cek | Uji pemahamanmu

:::cek
Nilai ${}^6\!\log 9 + {}^6\!\log 4$ adalah …

- [ ] 6
- [x] 2
- [ ] 36
- [ ] 13

Petunjuk: Tambah menjadi kali.
Pembahasan: ${}^6\!\log 36 = 2$, karena $6^2 = 36$.
:::

:::cek
Jika $\log 2 \approx 0,301$, nilai $\log 5$ kira-kira …

- [ ] 0,602
- [ ] 1,301
- [x] 0,699
- [ ] 1,505

Petunjuk: 5 adalah 10 dibagi 2.
Pembahasan: $\log 5 = \log 10 - \log 2 \approx 1 - 0,301 = 0,699$.
:::

:::cek
Bentuk ${}^2\!\log 8^5$ sama dengan …

- [x] 15
- [ ] 8
- [ ] 40
- [ ] 243

Petunjuk: Pangkatnya turun menjadi pengali.
Pembahasan: $5 \times {}^2\!\log 8 = 5 \times 3 = 15$.
:::
