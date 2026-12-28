---
judul: Panjang Busur dan Luas Juring
soal: 6, 9 | 8, 20 | 17
ringkas: Sepotong pizza adalah bagian dari satu lingkaran. Busur dan luasnya mengikuti bagian itu.
pola: matematika
sampul: gambar/pizza.webp
skrip: lingkaran
---

## Teka-teki | Potongan mana yang lebih besar?

![Pizza bundar yang dipotong menjadi delapan bagian sama besar, di samping pemotong roda dan tomat](gambar/pizza.webp)

Pizza ini berjari-jari 15 cm dan dipotong delapan. Di kedai sebelah, pizzanya berjari-jari 12 cm dan dipotong enam.

:::tebak potongan
Satu potong dari kedai mana yang lebih luas?
- * Pizza besar yang dipotong delapan
- Pizza kecil yang dipotong enam
- Keduanya sama luas
terbukti: Luasnya kira-kira 88 cm² dan 75 cm². Jari-jari sangat berpengaruh.
meleset: Potongan dari pizza besar kira-kira 88 cm², yang satunya hanya 75 cm².
:::

## Cari polanya | Ambil sepotong

:::alat juring Sepotong pizza
Ubah sudutnya dulu, lalu jari-jarinya.
misi: sepuluh | Ambil tepat sepersepuluh pizza
misi: sejari | Buat panjang busurnya kira-kira sama dengan jari-jarinya
misi: empat | Dengan sudut yang sama, buat luasnya empat kali
:::

Kalau jari-jarinya dua kali, busurnya juga dua kali. Luasnya menjadi empat kali.

## Kenapa begitu | Bagian dari satu putaran

:::svg gambar/bagian-lingkaran.svg
Juring dibatasi dua jari-jari dan sebuah busur. Tembereng dibatasi tali busur dan busurnya.
:::

Satu putaran penuh besarnya $360^\circ$. Sudut pusat $\alpha$ mengambil $\frac{\alpha}{360^\circ}$ dari putaran itu, jadi busur dan juringnya juga sebanyak itu.

## Rumus dan syaratnya | Kalikan dengan bagiannya

:::rumus Panjang busur dan luas juring
$$\text{panjang busur} = \frac{\alpha}{360^\circ} \times 2\pi r$$
$$\text{luas juring} = \frac{\alpha}{360^\circ} \times \pi r^2$$

$\alpha$ adalah sudut **pusat**. Kalau yang diketahui sudut keliling, kalikan dua dulu.
:::

Pakai $\pi \approx \frac{22}{7}$ kalau jari-jarinya kelipatan 7, dan $3,14$ untuk yang lain. Keduanya pembulatan. Nilai $\pi$ yang tepat tidak bisa ditulis habis, dan orang memburunya selama ribuan tahun.

:::cerita
### Abad ke-3 SM · Dijepit segi banyak
gambar: gambar/pasir.webp Lingkaran di pasir yang dijepit segi enam di dalam dan di luarnya
Archimedes menjepit lingkaran dengan segi banyak di dalam dan di luarnya, sampai 96 sisi. Dari situ ia tahu $\pi$ terletak di antara $\frac{223}{71}$ dan $\frac{22}{7}$.
### Abad ke-5 · Pecahan yang sangat dekat
gambar: gambar/batang-hitung.webp Batang-batang bambu tersusun berkelompok di atas kain merah
Zu Chongzhi di Tiongkok memakai $\frac{355}{113}$. Pecahan ini cocok sampai enam angka di belakang koma.
### Kira-kira 1600 · Tiga puluh lima angka
gambar: gambar/buku-angka.webp Buku tua berisi baris-baris angka, ditemani lilin dan pena bulu
Ludolph van Ceulen mendapat 35 angka di belakang koma. Caranya masih segi banyak seperti Archimedes, hanya jauh lebih sabar.
### Sumber
Sumber: MacTutor, Universitas St Andrews, [A history of Pi](https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/).
:::

## Contoh bertahap | Cari bagiannya dulu

:::bertahap
### Busur dan juring sekaligus
Juring berjari-jari 28 cm memiliki sudut pusat $45^\circ$. Berapa panjang busur dan luasnya? Pakai $\pi \approx \frac{22}{7}$.
1. Bagiannya $\frac{45}{360} = \frac18$ lingkaran.
2. Panjang busurnya $\frac18 \times 2 \times \frac{22}{7} \times 28 = 22$ cm.
3. Luasnya $\frac18 \times \frac{22}{7} \times 28^2 = 308$ cm².
### Keliling juring
Juring berjari-jari 10 cm bersudut $36^\circ$. Berapa kelilingnya? Pakai $\pi \approx 3,14$.
1. Bagiannya $\frac{36}{360} =$ [[1/10|0,1]].
2. Panjang busurnya $\frac{1}{10} \times 2 \times 3,14 \times 10 =$ [[6,28]] cm.
3. Tambahkan kedua jari-jarinya: $6,28 + 20 =$ [[26,28]] cm.
### Mulai dari sudut keliling
Titik $A$, $B$, dan $C$ terletak pada lingkaran berjari-jari 9 cm, dan $\angle ACB = 40^\circ$. Panjang busur $AB$ di seberang $C$ adalah $n\pi$ cm. Berapa $n$?
jawab: 4
keliru: 2 | Sudut $40^\circ$ itu sudut keliling. Sudut pusatnya dua kalinya.
keliru: 18 | Itu untuk luas juringnya. Yang ditanyakan panjang busur.
bahas: Sudut pusatnya $80^\circ$, jadi busurnya $\frac{80}{360} \times 2\pi \times 9 = 4\pi$ cm.
:::

## Jebakan umum | Busur, juring, dan kelilingnya

:::jebakan
### Rumus busur dipakai untuk luas
salah: Luas juring $= \frac{\alpha}{360^\circ} \times 2\pi r$
benar: Luas juring $= \frac{\alpha}{360^\circ} \times \pi r^2$
Luas bersatuan persegi, jadi jari-jarinya harus dikuadratkan.
### Keliling juring hanya busurnya
salah: Keliling juring sama dengan panjang busurnya
benar: Keliling juring adalah panjang busur ditambah $2r$
### Sudut keliling langsung dimasukkan
salah: $\angle ACB = 40^\circ$, jadi $\alpha = 40^\circ$
benar: $\alpha = 2 \times 40^\circ = 80^\circ$
:::

## Cek | Uji pemahamanmu

:::cek
Jarum menit sebuah jam panjangnya 10,5 cm. Dalam 10 menit, ujung jarum itu menempuh … (pakai $\pi \approx \frac{22}{7}$)

- [ ] 5,5 cm
- [x] 11 cm
- [ ] 57,75 cm
- [ ] 66 cm

Petunjuk: Dalam 60 menit jarumnya berputar satu putaran penuh.
Pembahasan: Sepuluh menit adalah $\frac16$ putaran, jadi $\frac16 \times 2 \times \frac{22}{7} \times 10,5 = 11$ cm. Jarak 66 cm adalah satu putaran penuh, dan 57,75 berasal dari rumus luas.
:::

:::cek
Panjang busur sebuah juring $8\pi$ cm dan jari-jarinya 12 cm. Sudut pusatnya …

- [ ] $20^\circ$
- [ ] $240^\circ$
- [x] $120^\circ$
- [ ] $60^\circ$

Petunjuk: Berapa bagian dari keliling lingkarannya?
Pembahasan: Keliling lingkarannya $24\pi$ cm, jadi busurnya $\frac13$ lingkaran atau $120^\circ$. Sudut $240^\circ$ muncul kalau kelilingnya dikira $12\pi$.
:::

:::cek
Juring bersudut $75^\circ$ pada lingkaran berjari-jari 12 cm memiliki luas …

- [x] $30\pi$ cm²
- [ ] $5\pi$ cm²
- [ ] $60\pi$ cm²
- [ ] $900\pi$ cm²

Petunjuk: Hitung luas lingkaran penuhnya dulu.
Pembahasan: Luas lingkarannya $144\pi$ cm², dan $\frac{75}{360} \times 144\pi = 30\pi$ cm². Bilangan $5\pi$ adalah panjang busurnya.
:::
