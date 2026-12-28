---
judul: Interferensi Cahaya
soal: 5, 13 | 13 | 13, 19
ringkas: Cahaya ditambah cahaya bisa menjadi gelap.
pola: sains
sampul: gambar/gelembung.webp
skrip: cahaya
---

## Masalah | Air sabun itu bening

![Anak meniup gelembung sabun yang kulitnya berkilau warna-warni](gambar/gelembung.webp)

Air sabun tidak punya warna. Begitu menjadi gelembung, kulitnya berwarna-warni.

:::tanya
Dari mana warna-warna itu datang?
:::

## Tebak dulu | Dua celah

Mulai dari yang sederhana: cahaya satu warna (**monokromatik**) dan dua celah. Ini percobaan Young.

:::tebak dua-celah
Sinar laser dilewatkan pada dua celah yang sangat sempit dan berdekatan. Di layar terlihat …
- dua garis terang
- satu bercak terang yang rata
- * banyak pita terang dan gelap
terbukti: Dua celah membuat banyak pita. Cari sebabnya di alat berikut.
meleset: Yang terlihat adalah banyak pita terang dan gelap. Cari sebabnya di alat berikut.
:::

## Simulasi | Cari tempat yang gelap

:::alat celah-ganda Laser dan dua celah
Gambarnya tidak berskala. Layarnya 2 m di belakang celah. Biru dan jingga hanya penanda jalan.
misi: gelap | Letakkan titik hijau di pita gelap pertama
misi: kedua | Letakkan titik hijau di pita terang ke-2
misi: renggang | Buat jarak antarpitanya selebar mungkin
:::

## Konsep dan contoh | Selisih jalan yang menentukan

:::svg gambar/celah-ganda.svg
Jalan dari celah bawah lebih panjang $d \sin\theta$. Selisih ini disebut **beda lintasan**.
:::

:::rumus Interferensi dua celah
Terang ke-$n$ (konstruktif), dengan $n = 0, 1, 2, \ldots$
$$d \sin\theta = n\lambda$$
Gelap ke-$n$ (destruktif), dengan $n = 1, 2, 3, \ldots$
$$d \sin\theta = \left(n - \tfrac{1}{2}\right)\lambda$$
Sudutnya kecil sekali, jadi
$$\sin\theta \approx \frac{y}{L}$$
$d$ jarak antarcelah, $L$ jarak ke layar, $y$ jarak dari terang pusat.
:::

:::contoh Laser merah
Dua celah berjarak 0,25 mm disinari laser 650 nm. Layarnya 2 m di belakang celah. Berapa jarak terang ke-1 dari terang pusat?

1. Ubah ke meter: $\lambda = 6,5 \times 10^{-7}$ m dan $d = 2,5 \times 10^{-4}$ m.
2. Untuk $n = 1$, $y = \frac{\lambda L}{d} = \frac{6,5 \times 10^{-7} \times 2}{2,5 \times 10^{-4}}$.
3. Hasilnya $y = 5,2 \times 10^{-3}$ m, atau 5,2 mm.

Jawaban: 5,2 mm
:::

:::bertahap
### Mencari pita gelap
Pita terang yang berdekatan berjarak 4 mm. Berapa jarak gelap ke-2 dari terang pusat?
1. Gelap ke-2 ada di $n - \frac{1}{2} = 1,5$ kali jarak antarpita.
2. Letaknya $1,5 \times 4 = 6$ mm.
### Mengganti warna
Cahaya merah 700 nm memberi jarak antarpita 3,5 mm. Diganti cahaya hijau 500 nm.
1. Celah dan layarnya tetap, jadi jarak antarpita sebanding dengan $\lambda$.
2. Jaraknya menjadi $3,5 \times \frac{500}{700} =$ [[2,5]] mm
### Mengukur panjang gelombang
Dua celah berjarak 0,2 mm, dan layarnya 1 m. Terang ke-3 berada 8,1 mm dari pusat. Berapa nm panjang gelombangnya?
jawab: 540
satuan: nm
keliru: 1620 | Itu 3 kali panjang gelombangnya. Bagi dengan $n = 3$.
keliru: 1.620 | Itu 3 kali panjang gelombangnya. Bagi dengan $n = 3$.
bahas: Dari $d \frac{y}{L} = n\lambda$, kamu dapat $\lambda = \frac{d\,y}{n\,L}$. Hasilnya $5,4 \times 10^{-7}$ m, atau 540 nm.
:::

:::info Catatan buku
Halaman 140 menyebut $\theta$ sudut antara sinar dan layar. Yang benar, $\theta$ diukur dari **garis tengah** yang tegak lurus layar. Deret 0, $\lambda$, $2\lambda$ di sana adalah beda lintasan, bukan beda fase. Untuk gelap pertama, buku memakai $n = 0$.
:::

## Di dunia nyata | Kembali ke gelembung

:::svg gambar/selaput-tipis.svg
Pantulan dari kulit depan dan kulit belakang bertemu di matamu. Ini **interferensi selaput tipis**.
:::

Tebal selaputnya menentukan warna yang dikuatkan. Tebalnya tidak rata, jadi warnanya bermacam-macam.

:::nyata
### Sayap kupu-kupu Morpho
ikon: kaca-pembesar
Birunya [bukan dari pigmen](https://www.webexhibits.org/causesofcolor/15A.html). Lapisan halus di sisiknya hanya menguatkan cahaya biru.
### Lensa tanpa silau
ikon: lensa
Lensa kacamata diberi lapisan sangat tipis. Kedua pantulannya saling menghapus, sehingga silaunya berkurang.
:::

## Cek | Uji pemahamanmu

:::cek
Dua gelombang cahaya tiba di layar dengan selisih jalan $2,5\lambda$. Di titik itu …

- [x] gelap, karena keduanya berlawanan fase
- [ ] terang, karena keduanya sefase
- [ ] terang, karena ada dua cahaya
- [ ] gelap, karena cahayanya tidak sampai

Petunjuk: Apakah 2,5 bilangan bulat?
Pembahasan: Selisihnya bukan bilangan bulat, melainkan lebih setengah gelombang. Puncak bertemu lembah.
:::

:::cek
Kedua celah dibuat lebih berdekatan. Pita-pita di layar menjadi …

- [ ] lebih rapat
- [ ] tetap jaraknya
- [x] lebih renggang
- [ ] lebih banyak dan lebih rapat

Petunjuk: Lihat letak $d$ di $y = \frac{n \lambda L}{d}$.
Pembahasan: $d$ ada di bawah, jadi $d$ yang lebih kecil membuat $y$ lebih besar.
:::

:::cek
Celah dan layar yang sama dipakai untuk laser merah, lalu laser biru. Pita birunya …

- [ ] sama jaraknya dengan pita merah
- [x] lebih rapat daripada pita merah
- [ ] lebih renggang daripada pita merah
- [ ] tidak terbentuk

Petunjuk: Panjang gelombang biru lebih pendek.
Pembahasan: Jarak antarpita sebanding dengan $\lambda$. Biru lebih pendek, jadi pitanya lebih rapat.
:::
