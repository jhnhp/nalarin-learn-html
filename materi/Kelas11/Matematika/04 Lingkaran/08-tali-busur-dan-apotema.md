---
judul: Tali Busur dan Apotema
soal: 4
ringkas: Garis dari pusat yang tegak lurus dengan tali busur selalu membaginya sama panjang.
pola: matematika
sampul: gambar/piring.webp
skrip: lingkaran
---

## Teka-teki | Sebesar apa piring utuhnya?

![Pecahan piring keramik berhias biru di tanah galian, di dekat kuas dan mistar hitam putih](gambar/piring.webp)

Dari satu pecahan, arkeolog bisa menghitung ukuran piring yang utuh. Mereka menandai beberapa titik di tepi aslinya.

:::tebak titik
Paling sedikit berapa titik yang harus ditandai?
- Satu titik
- Dua titik
- * Tiga titik
terbukti: Tiga titik di tepi menentukan tepat satu lingkaran.
meleset: Banyak lingkaran bisa melewati dua titik yang sama. Titik ketiga menyisakan tepat satu lingkaran.
:::

## Cari polanya | Utuhkan piringnya

:::alat pecahan Dari tiga titik ke piring utuh
$A$, $B$, dan $C$ ada di tepi asli piring itu.
misi: pusat | Temukan pusat piringnya
misi: tetap | Geser titik A atau C. Apakah pusatnya pindah?
misi: utuh | Atur jangka sampai lingkarannya menempel di tepi pecahan
:::

Garis sumbu tali busur mana pun selalu lewat pusat lingkarannya.

## Kenapa begitu | Segitiga sama kaki lagi

:::svg gambar/apotema.svg
Jarak tegak lurus $OM$ disebut **apotema** tali busur $AB$.
:::

$OA = OB$, jadi segitiga $OAB$ sama kaki. Garis dari $O$ yang tegak lurus dengan alasnya membagi alas itu menjadi dua bagian yang sama.

## Rumus dan syaratnya | Pythagoras setengah tali busur

:::rumus Panjang tali busur
$$AB = 2\sqrt{r^2 - d^2}$$

$d$ adalah apotemanya. Kalau $d = 0$, tali busurnya lewat pusat dan menjadi yang terpanjang, yaitu diameter.
:::

Pada lingkaran yang sama, tali busur yang sama panjang punya apotema dan busur yang sama.

![Kincir air kayu di tepi sungai, di samping rumah beratap merah. Bagian bawah kincirnya terendam](gambar/kincir.webp)

Kincir air ini berjari-jari 2,5 m. Berapa panjang garis airnya saat sebagian kincir terendam?

:::alat kincir-air Garis air pada kincir
Permukaan air adalah tali busur kincirnya.
misi: tiga | Buat garis airnya tepat 3 m
misi: empat | Buat garis airnya tepat 4 m
misi: lima | Buat garis air yang terpanjang
:::

:::info Catatan buku
Halaman 211 nomor 6b menulis tali busur $DE$ dengan lambang busur. Tali busur adalah ruas garis, jadi lambangnya $\overline{DE}$.
:::

## Contoh bertahap | Belah dua dulu

:::bertahap
### Mencari tali busur
Lingkaran berjari-jari 17 cm punya tali busur berjarak 8 cm dari pusat. Berapa panjangnya?
1. Setengah tali busur, apotema, dan jari-jari membentuk segitiga siku-siku.
2. Setengahnya $\sqrt{17^2 - 8^2} = 15$ cm.
3. Panjangnya $2 \times 15 = 30$ cm.
### Mencari apotema
Tali busur sepanjang 40 cm terletak pada lingkaran berjari-jari 29 cm.
1. Setengah tali busurnya [[20]] cm.
2. Apotemanya $\sqrt{29^2 - 20^2} =$ [[21]] cm.
### Jari-jari dari sebuah pecahan
Tali busur pada pecahan piring 24 cm. Dari tengah tali busur itu ke tepi piring 8 cm. Berapa jari-jari piringnya?
jawab: 13
satuan: cm
keliru: 14,4 | Itu jarak dari ujung tali busur ke tengah tepinya, bukan ke pusat.
keliru: 20 | Panjang 8 cm bukan apotema. Apotemanya $r - 8$.
bahas: Apotemanya $r - 8$, jadi $r^2 = 12^2 + (r - 8)^2$. Hasilnya $16r = 208$ dan $r = 13$ cm.
:::

## Jebakan umum | Setengah yang terlupa

:::jebakan
### Lupa mengalikan dua
salah: $AB = \sqrt{17^2 - 8^2}$
benar: $AB = 2\sqrt{17^2 - 8^2} = 30$ cm
### Sudut dua kali, tali busur dua kali
salah: Sudut pusat dari $60^\circ$ menjadi $120^\circ$, jadi tali busurnya dua kali
benar: Busurnya memang dua kali, tetapi tali busurnya kurang dari dua kali
Kalau jari-jarinya 10 cm, tali busurnya dari 10 cm menjadi kira-kira 17,3 cm.
:::

## Cek | Uji pemahamanmu

:::cek
Tali busur sepanjang 48 cm berjarak 10 cm dari pusat lingkaran. Jari-jari lingkaran itu …

- [ ] 49 cm
- [ ] 21,8 cm
- [ ] 34 cm
- [x] 26 cm

Petunjuk: Yang menjadi sisi segitiga adalah setengah tali busurnya.
Pembahasan: $\sqrt{24^2 + 10^2} = 26$ cm. Angka 49 muncul kalau tali busurnya tidak dibagi dua.
:::

:::cek
Diameter sebuah lingkaran 40 cm. Panjang tali busur yang apotemanya 12 cm adalah …

- [ ] 16 cm
- [x] 32 cm
- [ ] 38,2 cm
- [ ] 28 cm

Petunjuk: Berapa jari-jarinya?
Pembahasan: Jari-jarinya 20 cm, jadi setengah tali busurnya $\sqrt{20^2 - 12^2} = 16$ cm dan panjangnya 32 cm. Hasil 38,2 cm memakai diameter sebagai jari-jari.
:::

:::cek
Pada lingkaran yang sama, tali busur yang lebih dekat ke pusat pasti …

- [ ] lebih pendek
- [ ] sama panjang
- [x] lebih panjang
- [ ] menjadi diameter

Petunjuk: Ingat garis air saat kincirnya makin terendam.
Pembahasan: Makin kecil $d$, makin besar $\sqrt{r^2 - d^2}$. Tali busurnya baru menjadi diameter kalau $d = 0$.
:::
