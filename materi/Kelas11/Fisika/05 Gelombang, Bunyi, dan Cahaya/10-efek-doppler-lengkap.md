---
judul: Sirene yang Nadanya Turun Saat Lewat
soal: 17, 18
ringkas: Gelombang di depan ambulans merapat, dan di belakangnya merenggang.
pola: sains
sampul: gambar/ambulans.webp
skrip: bunyi
---

## Masalah | Nadanya tiba-tiba turun

![Ambulans melaju di jalan kampung. Dua anak di trotoar mendengar sirenenya, satu menunjuk dan satu menutup telinga](gambar/ambulans.webp)

Sirene ambulans terdengar tinggi saat mendekat. Begitu ambulansnya lewat, nadanya turun.

:::tanya
Sirenenya tidak berubah. Lalu apa yang berubah?
:::

## Cerita penemuannya | Terompet di atas kereta

:::cerita
### 1842 · Praha
gambar: gambar/cerita-1842.webp Teropong di balkon menghadap langit malam, dua bintang yang berdekatan berwarna jingga dan biru
Christian Doppler menduga warna bintang dipengaruhi geraknya. Gelombang cahayanya merapat saat bintang mendekat, dan merenggang saat menjauh.
### Februari 1845 · Belanda
gambar: gambar/cerita-1845-salju.webp Lokomotif uap menarik gerbong terbuka di tengah hujan salju
Buys Ballot ingin mengujinya dengan bunyi: peniup terompet di atas kereta. Hujan es dan salju menggagalkan percobaannya.
### Juni 1845 · Dicoba lagi
gambar: gambar/cerita-1845-terompet.webp Lokomotif uap di hari cerah, di gerbong terbukanya berdiri para peniup terompet
Kali ini berhasil. Nadanya terdengar setengah nada lebih tinggi saat kereta mendekat, dan setengah nada lebih rendah saat menjauh.
### 1868 · Kembali ke bintang
gambar: gambar/cerita-1868.webp Teropong besar mengarah ke bintang terang, di sampingnya dua pita spektrum dengan satu garis gelap yang bergeser
William Huggins menemukan garis gelap pada cahaya bintang Sirius sedikit bergeser. Sejak itu, gerak bintang bisa diukur dari cahayanya.
### Sumber
Sumber: [Physics Today](https://physicstoday.aip.org/features/the-fall-and-rise-of-the-doppler-effect), [KNMI](https://www.knmi.nl/over-het-knmi/nieuws/doppler-experiment-buys-ballot-160-jaar-geleden), dan [American Institute of Physics](https://history.aip.org/exhibits/cosmology/tools/tools-measure-velocities.htm).
:::

## Tebak dulu | Lurus ke arahmu

:::tebak nada
Ambulans melaju lurus ke arahmu dengan laju tetap. Selama mendekat, nada sirenenya …
- makin lama makin tinggi
- * lebih tinggi dari aslinya, dan tetap
- sama seperti aslinya, hanya makin keras
terbukti: Yang makin besar hanya kerasnya. Tinggi nadanya tetap sampai ambulans itu lewat. Dengarkan di alat berikut.
meleset: Nadanya lebih tinggi dan tetap, yang makin besar hanya kerasnya. Dengarkan di alat berikut.
:::

## Simulasi | Berpapasan dengan ambulans

:::alat doppler Sirene 640 Hz
Setiap lingkaran adalah satu **muka gelombang**. Di gambar, laju kendaraan dibuat tiga kali lebih besar supaya terlihat. Angka frekuensinya sesuai laju sebenarnya.
misi: sumber | Motornya diam. Atur laju ambulans supaya terdengar 680 Hz saat mendekat
misi: pendengar | Ambulansnya diam. Buat pengendara motor tetap mendengar nada yang lebih tinggi
misi: besar | Buat nada saat mendekat lebih dari 750 Hz
:::

## Konsep dan contoh | Mendekat naik, menjauh turun

:::rumus Efek Doppler
$$f_p = \dfrac{v \pm v_p}{v \pm v_s} \times f_s$$
$f_s$ frekuensi sumber, $f_p$ frekuensi yang didengar, $v$ cepat rambat bunyi, $v_p$ laju pendengar, dan $v_s$ laju sumber.
:::

:::svg gambar/tanda-doppler.svg
Pilih tanda yang membuat frekuensinya **naik saat mendekat** dan **turun saat menjauh**.
:::

:::contoh Klakson kereta
Kereta melaju 15 m/s sambil membunyikan klakson 650 Hz. Cepat rambat bunyi 340 m/s. Berapa frekuensi yang didengar orang di peron saat kereta mendekat?

1. Orang di peron diam, jadi $v_p = 0$.
2. Keretanya mendekat, jadi penyebutnya dikurangi: $340 - 15 = 325$
3. $f_p = \dfrac{340}{325} \times 650 = 680$ Hz

Jawaban: 680 Hz
:::

:::bertahap
### Motor mendekati sirene
Sebuah sirene diam berbunyi 680 Hz. Motormu mendekatinya 10 m/s. Cepat rambat bunyi 340 m/s.
1. Sirenenya diam, jadi $v_s = 0$. Kamu mendekat, jadi pembilangnya ditambah.
2. $f_p = \dfrac{340 + 10}{340} \times 680 = 700$ Hz
### Dikejar mobil pemadam
Mobil pemadam melaju 40 m/s dengan sirene 600 Hz. Mobilmu di depannya, searah, 10 m/s. Cepat rambat bunyi 340 m/s.
1. Kamu menjauhi sirene. Pembilangnya $340 - 10 =$ [[330]]
2. Sirene mendekatimu. Penyebutnya $340 - 40 =$ [[300]]
3. Frekuensi yang kamu dengar [[660]] Hz
### Menebak laju kereta
Peluit kereta berfrekuensi 450 Hz. Dari peron, peluit itu terdengar 500 Hz. Cepat rambat bunyi 340 m/s. Berapa laju kereta yang mendekat itu?
jawab: 34
satuan: m/s
keliru: 306 | Itu $340 - v_s$. Kurangkan sekali lagi dari 340.
keliru: 37,8 | Itu untuk pendengar yang bergerak. Di sini yang bergerak keretanya.
bahas: $\dfrac{340}{340 - v_s} = \dfrac{500}{450}$, jadi $340 - v_s = 340 \times \dfrac{450}{500} = 306$ dan $v_s = 34$ m/s.
:::

:::info Catatan buku
Persamaan 5.13 di halaman 133 berakhir dengan $v_s$. Huruf terakhir itu seharusnya $f_s$, frekuensi sumber.
:::

## Di dunia nyata | Mengukur laju dengan gelombang

:::nyata
### Alat ukur laju kendaraan
ikon: spidometer
Alat ini mengirim gelombang radio ke mobil. Pantulannya berubah frekuensi, dan dari perubahan itu lajunya dihitung.
### USG aliran darah
ikon: gelombang
Gema dari sel darah yang bergerak juga berubah frekuensinya. Dokter bisa melihat ke mana dan seberapa cepat darah mengalir.
:::

## Cek | Uji pemahamanmu

:::cek
Sirene ambulans yang mendekat terdengar lebih tinggi, karena …

- [ ] bunyinya merambat lebih cepat ke depan
- [ ] sopirnya menaikkan nada sirene
- [ ] bunyinya makin keras
- [x] jarak antargelombang di depannya lebih pendek

Petunjuk: Lihat lingkaran gelombang di depan ambulans.
Pembahasan: Ambulans mengejar gelombang yang baru dikirimnya, jadi gelombangnya merapat. Cepat rambat bunyinya tetap.
:::

:::cek
Mobilmu dan ambulans melaju searah dengan laju yang sama. Nada sirene yang kamu dengar …

- [ ] lebih tinggi daripada aslinya
- [x] sama seperti aslinya
- [ ] lebih rendah daripada aslinya
- [ ] naik turun bergantian

Petunjuk: Apakah jarak kalian berubah?
Pembahasan: Pembilang dan penyebutnya sama, karena satu mendekat dan satu menjauh dengan laju yang sama. Nadanya tidak berubah.
:::

:::cek
Sirene 600 Hz diam di tepi jalan. Motor menjauhinya dengan laju 17 m/s, dan cepat rambat bunyi 340 m/s. Pengendaranya mendengar …

- [x] 570 Hz
- [ ] 540 Hz
- [ ] 600 Hz
- [ ] 630 Hz

Petunjuk: Yang bergerak pendengarnya, dan ia menjauh.
Pembahasan: $f_p = \dfrac{340 - 17}{340} \times 600 = 570$ Hz
:::
