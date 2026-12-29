---
judul: Dari Sampel ke Seluruhnya
soal: 17
ringkas: Air kolamnya keruh. Bagaimana menghitung ikannya tanpa menguras kolam?
pola: matematika
sampul: gambar/kolam-ikan.webp
skrip: sampel
---
## Teka-teki | Menghitung ikan yang tidak kelihatan

![Petani memegang jaring di tepi kolam. Dua ikan di dekat permukaan bermanik merah](gambar/kolam-ikan.webp)

Petani menangkap 40 ikan, memberinya manik merah, lalu melepasnya. Seminggu kemudian ia menangkap 50 ikan, dan 8 di antaranya bermanik.

:::tebak kolam
Kira-kira berapa ikan di kolam itu?
- 90
- * 250
- 400
- 2.000
terbukti: Di tangkapan kedua, 8 dari 50 ikan bermanik, yaitu 0,16. Kalau 40 ikan itu juga 0,16 dari isi kolam, isinya $40 : 0,16 = 250$ ekor.
meleset: Di tangkapan kedua, 8 dari 50 ikan bermanik, yaitu 0,16. Anggap di seluruh kolam bagiannya sama. Jadi 40 ikan itu 0,16 dari isi kolam, dan isinya $40 : 0,16 = 250$ ekor.
:::

## Cari polanya | Tandai, lepas, tangkap lagi

:::alat kolam Hitung tanpa menguras
Banyak ikan di setiap kolam baru dirahasiakan.
misi: duga | Dapatkan taksiran pertamamu
misi: ulang | Kumpulkan lima taksiran dari kolam yang sama
misi: dekat | Kuras kolamnya, dan buktikan rata-rata taksiranmu meleset paling banyak 10%
:::

## Kenapa begitu | Bagiannya sama di sampel dan di kolam

:::svg gambar/bagian-sama.svg
Setelah ikannya berbaur, bagian yang bermanik di tangkapan kira-kira sama dengan bagian yang bermanik di seluruh kolam.
:::

Peneliti memakai cara ini untuk [menaksir jumlah hewan liar](https://en.wikipedia.org/wiki/Mark_and_recapture).

## Rumus dan syaratnya | Bagian di sampel, dikali seluruhnya

:::rumus Menaksir dari sampel
$$\text{taksiran} = \frac{\text{banyak di sampel}}{\text{ukuran sampel}} \times N$$
$N$ adalah ukuran populasi. Syaratnya, sampelnya acak. Hasilnya tetap perkiraan, dan sampel yang lebih besar biasanya memberi taksiran yang lebih dekat.
:::

## Contoh bertahap | Rumah, burung, dan kolam lain

:::bertahap
### Kompor listrik
Dari 80 rumah yang diundi, 28 memakai kompor listrik. Di desa itu ada 1.200 rumah. Berapa taksiran seluruhnya?
1. Bagiannya di sampel $\frac{28}{80} = 0,35$.
2. Taksirannya $0,35 \times 1.200 = 420$ rumah.
### Kawanan burung
Foto udara kawanan burung dibagi menjadi 60 petak sama besar. Lima petak yang diundi berisi 18, 25, 21, 16, dan 20 burung. Berapa taksiran seluruhnya?
1. Rata-rata satu petak $\frac{18 + 25 + 21 + 16 + 20}{5} = {}$ [[20]] burung.
2. Taksiran seluruhnya $60 \times 20 = {}$ [[1.200]] burung.
### Giliranmu
Di kolam lain, 60 ikan ditandai. Dari 75 ikan yang ditangkap lagi, 9 bertanda. Berapa taksiran isi kolamnya?
jawab: 500
satuan: ekor
keliru: 135 | Kedua tangkapan tidak dijumlahkan, karena ada ikan yang tertangkap dua kali.
bahas: Bagian yang bertanda $\frac{9}{75} = 0,12$. Isi kolamnya $60 : 0,12 = 500$ ekor.
:::

## Jebakan umum | Kira-kira tetap kira-kira

:::jebakan
### Taksiran dikira pasti
salah: Tepat 420 rumah memakai kompor listrik
benar: Kira-kira 420 rumah memakai kompor listrik
Kalau 80 rumah lain yang terundi, taksirannya bisa sedikit berbeda.
### Populasinya keliru
salah: Sampel dari satu sekolah dipakai untuk semua remaja Indonesia
benar: Sampel dari satu sekolah hanya menggambarkan sekolah itu
Sampel mewakili populasi tempat ia diundi.
:::

## Cek | Uji pemahamanmu

:::cek
Dari 150 kemasan yang diundi, 6 bocor. Gudangnya berisi 4.000 kemasan. Perkiraan banyak kemasan yang bocor adalah …

- [ ] 24
- [x] 160
- [ ] 240
- [ ] 600

Petunjuk: Hitung dulu bagian yang bocor di sampel.
Pembahasan: Bagiannya $\frac{6}{150} = 0,04$, jadi perkiraannya $0,04 \times 4.000 = 160$ kemasan.
:::

:::cek
Dua sampel acak yang ukurannya sama diambil dari satu sekolah. Rata-rata lama tidurnya 7,1 jam dan 7,4 jam. Penjelasan yang paling masuk akal adalah …

- [ ] salah satu sampelnya pasti salah hitung
- [ ] kedua sampelnya tidak acak
- [x] siswa yang terundi di kedua sampel berbeda
- [ ] lama tidur seluruh sekolah berubah

Petunjuk: Bayangkan kamu menangkap ikan berkali-kali dari kolam yang sama.
Pembahasan: Setiap undian memilih siswa yang berbeda, jadi rata-ratanya wajar naik turun sedikit.
:::

:::cek
Dari 600 semangka, 25 diundi dan ditimbang. Rata-rata beratnya 4,2 kg. Taksiran berat seluruh semangka adalah …

- [ ] 105 kg
- [ ] 630 kg
- [ ] 1.050 kg
- [x] 2.520 kg

Petunjuk: Anggap rata-rata berat semua semangka juga 4,2 kg.
Pembahasan: $600 \times 4,2 = 2.520$ kg.
:::
