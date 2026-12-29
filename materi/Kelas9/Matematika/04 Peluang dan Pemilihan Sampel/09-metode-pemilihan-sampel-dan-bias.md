---
judul: Sampel yang Mewakili
soal: 14, 18
ringkas: Rasa sup sepanci besar bisa diketahui dari satu sendok. Apa syaratnya?
pola: matematika
sampul: gambar/panci-sop.webp
skrip: sampel
lama: konsep-populasi-dan-sampel
---
## Teka-teki | Satu sendok dari panci besar

![Juru masak mencicipi sesendok sup. Di meja ada panci merah yang besar dan panci biru yang kecil](gambar/panci-sop.webp)

Satu sendok cukup untuk mengetahui asinnya sup di panci biru yang kecil.

:::tebak sendok
Berapa banyak yang perlu dicicipi dari panci merah yang jauh lebih besar?
- Beberapa mangkuk, karena supnya lebih banyak
- * Satu sendok juga, asal supnya diaduk dulu
- Semuanya, supaya pasti
terbukti: Setelah diaduk rata, setiap sendok mewakili seluruh panci. Yang menentukan adukannya, bukan besar pancinya.
meleset: Setelah diaduk rata, setiap sendok mewakili seluruh panci, sebesar apa pun pancinya. Jadi satu sendok cukup, asal supnya diaduk dulu.
:::

## Cari polanya | Menaksir tinggi badan satu sekolah

:::alat sampel Ambil sampelnya
Sekolah rekaan ini punya 400 siswa, 40 di antaranya anggota klub basket.
misi: acak | Ambil 5 sampel acak berisi 30 siswa atau lebih
misi: basket | Ukur semua 400 siswa, lalu ambil 40 anggota klub basket. Apakah sampel besar menolong?
misi: kecil | Cari sampel acak berisi 10 siswa atau kurang yang selisihnya lebih dari 3 cm
:::

## Kenapa begitu | Jutaan jawaban pun bisa meleset

:::info Ramalan tahun 1936
Majalah *Literary Digest* mengumpulkan sekitar 2,4 juta jawaban, lalu meramalkan Landon menang di pemilihan presiden Amerika Serikat. Ternyata Roosevelt yang menang dengan sekitar 62% suara. Nama yang disurvei diambil dari daftar telepon dan pemilik mobil, yang waktu itu kebanyakan orang berada. Sumber: [Emory](https://math.oxford.emory.edu/site/math117/historicalBlunders/) dan [ProQuest](https://about.proquest.com/en/blog/2016/That-Time-the-Literary-Digest-Poll-Got-1936-Election-Wrong/).
:::

## Rumus dan syaratnya | Sebagian untuk semuanya

:::svg gambar/sampel-acak.svg
latar: gambar/populasi.webp
Semua siswa ini populasinya. Delapan yang berbingkai biru terpilih lewat undian, jadi letaknya tersebar.
:::

:::definisi Populasi dan sampel
**Populasi**: semua orang atau benda yang ingin diketahui.

**Sampel**: sebagian populasi yang benar-benar diperiksa.

**Sampel acak**: dipilih dengan undian, sehingga setiap anggota populasi sama mungkin terpilih.
:::

Sampel yang mirip dengan populasinya disebut **representatif**. Sampel yang condong ke satu pihak disebut **bias**.

## Contoh bertahap | Kantin, undian, dan tiga angkatan

:::bertahap
### Survei di kantin
Pengelola kantin ingin tahu minuman kesukaan semua siswa. Ia bertanya kepada 50 siswa yang jajan pada hari Senin. Di mana kelemahannya?
1. Populasinya semua siswa di sekolah itu.
2. Sampelnya 50 siswa yang jajan pada hari Senin.
3. Siswa yang membawa bekal tidak mungkin terpilih, jadi sampelnya bias.
### Peluang terpilih
Dari 360 siswa, 45 diundi menjadi sampel. Berapa peluang setiap siswa terpilih?
1. Bagi ukuran sampel dengan ukuran populasi: $\frac{45}{360}$, yaitu 1 dari [[8]].
2. Dalam desimal, peluangnya $1 : 8 = {}$ [[0,125]].
### Giliranmu
Kelas 7 punya 200 siswa, Kelas 8 punya 160, dan Kelas 9 punya 140. Sampel berisi 50 siswa dibagi menurut besar angkatannya. Berapa siswa dari Kelas 8?
jawab: 16
satuan: siswa
keliru: 17 | Ketiga angkatan tidak sama besar, jadi jangan dibagi tiga.
bahas: Kelas 8 mengisi $\frac{160}{500} = 0,32$ dari seluruh siswa. Di sampel, bagiannya $0,32 \times 50 = 16$ siswa.
:::

## Jebakan umum | Besar dan acak

:::jebakan
### Besar dikira pasti tepat
salah: Survei daring diisi 10.000 orang, jadi hasilnya pasti tepat
benar: Survei daring hanya menggambarkan orang yang melihat dan mau mengisinya
Perhatikan dulu cara memilihnya, baru banyaknya.
### Asal tunjuk dikira acak
salah: Sepuluh teman yang duduk di dekatku adalah sampel acak
benar: Sepuluh nama yang diundi dari daftar semua siswa adalah sampel acak
Acak berarti diundi, bukan mengambil yang mudah.
:::

## Cek | Uji pemahamanmu

:::cek
Sekolah ingin tahu lama perjalanan siswa dari rumah. Cara memilih sampel yang paling bias adalah …

- [ ] mengundi 40 nama dari daftar semua siswa
- [ ] mengundi 5 nama dari setiap kelas
- [ ] mengambil setiap nama ke-10 dari daftar semua siswa
- [x] menanyai 40 siswa yang tiba paling pagi

Petunjuk: Cari cara yang membuat sebagian siswa hampir tidak mungkin terpilih.
Pembahasan: Siswa yang tiba paling pagi mungkin rumahnya dekat, jadi mereka tidak mewakili semua siswa. Ketiga cara lain memberi kesempatan kepada siswa dari seluruh sekolah.
:::

:::cek
Pabrik menguji daya tahan lampu dengan menyalakannya sampai mati. Pabrik itu cukup menguji 20 lampu yang diundi, karena …

- [x] lampu yang sudah diuji tidak bisa dijual lagi
- [ ] sampel berisi 20 selalu cukup untuk produk apa pun
- [ ] lampu yang terundi pasti lampu terbaik
- [ ] populasinya hanya 20 lampu

Petunjuk: Apa yang terjadi pada lampu setelah diuji?
Pembahasan: Kalau semuanya diuji, tidak ada lampu yang tersisa untuk dijual. Sampel acak memberi gambaran tanpa menghabiskan populasinya.
:::

:::cek
Penjaga hutan mengukur 80 pohon jati yang diundi untuk menaksir rata-rata tinggi pohon jati di hutannya. Populasinya adalah …

- [ ] 80 pohon jati yang diukur
- [x] semua pohon jati di hutan itu
- [ ] semua pohon di hutan itu
- [ ] semua pohon jati di Indonesia

Petunjuk: Populasi adalah semua yang ingin diketahui.
Pembahasan: Yang ingin diketahui adalah tinggi pohon jati di hutan itu, jadi itulah populasinya. Kedelapan puluh pohon yang diukur adalah sampelnya.
:::
