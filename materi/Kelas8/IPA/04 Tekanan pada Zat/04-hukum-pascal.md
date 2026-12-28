---
judul: Hukum Pascal
soal: 4, 11, 16
ringkas: Sopir mengangkat truk bermuatan dengan satu tangan. Atur dongkraknya, pompa, dan lihat apa yang harus dibayar.
pola: sains
sampul: gambar/dongkrak-truk.webp
skrip: tekanan
---
## Masalah | Satu tangan melawan truk

![Sopir berjongkok memegang tuas dongkrak merah yang menahan bagian belakang truk bermuatan karung](gambar/dongkrak-truk.webp)

Ban truk ini bocor di pinggir jalan. Sopirnya memasang dongkrak hidrolik di bawah truk, lalu memompa tuasnya. Dorongan yang masuk ke dongkrak hanya 300 N, padahal bagian truk yang terangkat beratnya 24.000 N. (Angka contoh.)

:::tanya
Dongkrak itu tidak punya mesin. Dari mana sisa gayanya datang?
:::

## Tebak dulu | Seberapa tinggi truknya naik?

:::tebak naik
Di dalam dongkrak ada dua penghisap yang dihubungkan oleh minyak. Yang kecil didorong sopir, yang besar mengangkat truk. Setiap penghisap kecil turun 20 cm, truknya naik …
- * kurang dari 1 cm
- 20 cm juga
- lebih dari 20 cm, karena gayanya diperbesar
terbukti: Minyak dari tabung yang sempit menyebar di tabung yang jauh lebih lebar, jadi permukaannya hanya naik sedikit.
meleset: Naiknya kurang dari 1 cm. Minyak dari tabung yang sempit menyebar di tabung yang jauh lebih lebar, jadi permukaannya hanya naik sedikit.
:::

## Simulasi | Pompa sampai mobilnya naik

:::alat dongkrak Angkat mobilnya
Atur luas dan gayanya, lalu pompa. Pelat di atas penghisap kecil juga bisa ditekan dengan jari. Dua bola kecil di salurannya adalah katup, jadi minyak hanya mengalir ke kanan. Mobilnya diperkecil.
misi: angkat | Angkat mobil 12.000 N dengan gaya paling besar 100 N
misi: tinggi | Naikkan mobilnya sampai 5 cm, lalu lihat sudah berapa jauh penghisap kecil turun
misi: udara | Masukkan gelembung udara ke minyaknya, lalu pompa sekali
:::

## Konsep dan contoh | Tekanan yang diteruskan

Sisa gayanya datang dari luas penghisap besar. Dorongan sopir menjadi tekanan di minyak, dan tekanan yang sama muncul di bawah penghisap besar yang jauh lebih luas.

:::definisi Hukum Pascal
Tekanan yang diberikan pada zat cair di ruang tertutup diteruskan sama besar ke segala arah, sampai ke setiap dindingnya.
:::

Contohnya, mobil 12.000 N bisa terangkat dengan setelan ini:

| Penghisap | kecil | besar |
|---|--:|--:|
| Luas | 5 cm² | 600 cm² |
| Tekanan | 200.000 Pa | 200.000 Pa |
| Gaya | 100 N | 12.000 N |
| Sekali pompa | 20 cm | 0,17 cm |

Gayanya menjadi 120 kali lebih besar, tetapi jaraknya 120 kali lebih kecil. Gaya yang besar itu dibayar dengan memompa berkali-kali.

:::rumus Dongkrak hidrolik
$$\frac{F_1}{A_1} = \frac{F_2}{A_2}$$

Angka 1 untuk penghisap kecil, angka 2 untuk penghisap besar. Satuan luasnya boleh cm², asal keduanya sama.

Minyak yang pindah juga sama banyak: $A_1 \times s_1 = A_2 \times s_2$, dengan $s$ jarak gerak penghisapnya.
:::

:::bertahap Hitung dongkraknya
### Dongkrak di pinggir jalan
Penghisap kecil dongkrak sopir tadi 3 cm², yang besar 240 cm². Penghisap kecilnya didorong 300 N. Berapa gaya angkatnya, dan seberapa tinggi truknya naik setiap penghisap kecil turun 20 cm?
1. $F_2 = 300 \times \dfrac{240}{3} = 24.000$ N.
2. $s_2 = 20 \times \dfrac{3}{240} = 0,25$ cm.
### Kursi pangkas rambut
Kursi beserta orangnya 1.500 N. Penghisapnya 4 cm² dan 100 cm². Berapa gaya di penghisap kecil?
1. Penghisap besar $100 : 4 =$ [[25]] kali lebih luas.
2. Gaya di penghisap kecil $1.500 : 25 =$ [[60]] N.
### Giliranmu
Sebuah mesin pres menekan dengan gaya 4.800 N. Penghisap kecilnya 5 cm² dan didorong 80 N. Berapa luas penghisap besarnya?
jawab: 300
satuan: cm²
keliru: 60 | Itu perbandingan gayanya. Kalikan dengan luas penghisap kecil.
bahas: $A_2 = 5 \times \dfrac{4.800}{80} = 300$ cm².
:::

### Rem yang memakai hukum Pascal

:::svg gambar/rem.svg
latar: gambar/rem.webp
Di rem cakram motor, tekanan dari jarimu diteruskan minyak rem sampai ke dua penghisap besar. Keduanya menjepit cakram dari kiri dan kanan.
:::

:::info Catatan buku
Halaman 124 menulis pompa hidrolik berisi udara atau minyak. Alat **hidrolik** memakai zat cair, karena zat cair hampir tidak bisa dimampatkan. Alat yang memakai udara tekan disebut **pneumatik**.
:::

## Di dunia nyata | Dari rem motor sampai ekskavator

:::nyata
### Rem yang terasa kosong
ikon: spidometer
Udara yang terjebak di minyak rem [bekerja seperti bantal](https://www.manualslib.com/manual/804522/Suzuki-Vl125.html?page=30): sebagian besar tekanannya habis untuk memampatkan udara itu. Karena itu setelah minyak rem diganti, udaranya dikeluarkan dulu.
### Alat berat
ikon: gir
Batang mengilap di lengan ekskavator adalah batang penghisap. [Minyak bertekanan tinggi](https://products.unitedtractors.com/en/berita/sistem-hidrolik-pada-excavator-cara-kerjanya/) mendorongnya maju mundur, dan itulah yang menggerakkan lengannya.
:::

## Cek | Uji pemahamanmu

:::cek
Dua suntikan dihubungkan dengan selang berisi air. Luas penghisapnya 2 cm² dan 10 cm². Penghisap kecil ditekan 15 N. Penghisap besar mendorong dengan gaya …

- [x] 75 N
- [ ] 3 N
- [ ] 15 N
- [ ] 150 N

Petunjuk: Berapa kali lebih luas penghisap besarnya?
Pembahasan: Luasnya 5 kali lebih besar, jadi gayanya juga 5 kali: $15 \times 5 = 75$ N. Jawaban 3 N terjadi kalau yang ditekan penghisap besar.
:::

:::cek
Tekanan minyak rem di dekat tuas 400.000 Pa. Penghisap di roda depan lebih lebar dan letaknya jauh dari tuas. Tekanan minyak di sana …

- [ ] lebih kecil, karena jauh dari tuas
- [ ] lebih besar, karena penghisapnya lebih lebar
- [x] tetap 400.000 Pa
- [ ] nol, karena minyaknya tidak mengalir

Petunjuk: Yang diteruskan sama besar itu tekanannya atau gayanya?
Pembahasan: Tekanannya diteruskan sama besar ke seluruh minyak. Yang bertambah adalah gayanya, karena bidang yang ditekan lebih luas.
:::

:::cek
Sebuah dongkrak memperbesar gaya 60 kali. Supaya mobilnya naik 5 cm, penghisap kecil harus turun seluruhnya sejauh …

- [ ] 12 cm
- [ ] 60 cm
- [ ] 0,08 cm
- [x] 300 cm

Petunjuk: Gaya yang lebih besar dibayar dengan jarak.
Pembahasan: Jaraknya juga 60 kali: $60 \times 5 = 300$ cm. Itu ditempuh sedikit demi sedikit dengan memompa berkali-kali.
:::
