---
judul: Viskositas
soal: 12 | | 12
ringkas: Cairan kental sulit digeser. Kekentalannya bisa diukur dari gaya untuk menarik sebuah pelat.
pola: sains
sampul: gambar/aspal.webp
skrip: statis
---

## Masalah | Tetes yang ditunggu puluhan tahun

![Corong berisi aspal hitam di bawah sungkup kaca, setetes aspal menggantung di ujungnya. Di sampingnya, pecahan aspal dan sebuah palu](gambar/aspal.webp)

Dipukul palu, aspal ini pecah seperti kaca. Namun di corong, ia menetes sangat lambat. Percobaan ini dimulai tahun 1927 dan baru menghasilkan sembilan tetes. [Sumber: The University of Queensland](https://smp.uq.edu.au/node/32)

:::tanya
Jadi, aspal ini padat atau cair?
:::

## Tebak dulu | Madu di antara dua pelat

:::tebak madu-tengah
Madu mengisi celah di antara dua pelat. Pelat atas ditarik, pelat bawah diam. Madu tepat di tengah celah bergerak …
- secepat pelat atas
- * setengah laju pelat atas
- tidak bergerak
terbukti: Madu menempel di kedua pelat, jadi lajunya berubah sedikit demi sedikit dari atas ke bawah.
meleset: Lajunya setengah laju pelat atas. Madu menempel di kedua pelat, jadi lajunya berubah sedikit demi sedikit.
:::

## Simulasi | Tarik pelat di atas cairan

:::alat pelat Pelat, cairan, dan garis tinta
Garis merah muda adalah tinta di dalam cairan. Perhatikan kemiringannya saat pelat ditarik.
misi: garis | Coba tiga laju. Bagaimana letak titik-titiknya di grafik?
misi: celah | Buat gayanya dua kali lipat hanya dengan mengubah tebal lapisan
misi: ringan | Tarik pelat di atas madu dengan gaya di bawah 1,5 N
:::

## Konsep dan contoh | Lapisan yang saling menahan

Cairan mengalir seperti tumpukan lapisan yang saling menahan. Ukuran kekentalannya disebut **viskositas** atau koefisien viskositas, $\eta$ (dibaca eta).

:::svg gambar/lapisan.svg
Makin dekat ke pelat bawah, lapisannya makin lambat.
:::

:::rumus Gaya untuk menarik pelat
$$F = \eta \frac{A v}{h}$$

$A$ luas pelat, $v$ lajunya, dan $h$ tebal lapisan cairan. Satuan $\eta$ adalah Pa·s.
:::

:::contoh Lantai yang tertumpah minyak
Sepatu menginjak lapisan minyak goreng setebal 0,1 mm, $\eta = 0,06$ Pa·s. Luas sol yang menyentuh minyak 0,015 m². Berapa gaya gesek minyaknya saat sepatu meluncur 1 m/s?

1. Tebal lapisannya $h = 0,1$ mm $= 0,0001$ m.
2. $F = \eta \frac{A v}{h} = 0,06 \times \frac{0,015 \times 1}{0,0001} = 9$ N.

Jawaban: 9 N
:::

:::bertahap
### Kartu di atas madu
Kartu 0,005 m² ditarik 0,02 m/s di atas lapisan madu setebal 1 mm, $\eta = 5$ Pa·s. Berapa gayanya?
1. Tebal lapisannya 1 mm $= 0,001$ m.
2. $F = 5 \times \frac{0,005 \times 0,02}{0,001} = 0,5$ N.
### Semuanya berubah
Sebuah pelat ditarik 6 N. Lajunya lalu dijadikan 3&nbsp;kali, dan tebal lapisannya dijadikan 2&nbsp;kali.
1. Laju 3&nbsp;kali membuat gayanya 3&nbsp;kali: $6 \times 3 =$ [[18]] N.
2. Lapisan 2&nbsp;kali lebih tebal membagi dua gayanya, menjadi [[9]] N.
### Mengukur sirop
Pelat 0,04 m² perlu ditarik 1,5 N supaya bergerak tetap 0,05 m/s di atas lapisan sirop setebal 2 mm. Berapa viskositas siropnya?
jawab: 1,5
satuan: Pa·s
keliru: 1500 | Tebal lapisannya masih dalam mm. Ubah ke meter.
bahas: $\eta = \frac{F h}{A v} = \frac{1,5 \times 0,002}{0,04 \times 0,05} = 1,5$, jadi viskositas siropnya 1,5 Pa·s.
:::

## Di dunia nyata | Dari air sampai aspal

:::svg gambar/tangga-kental.svg
Setiap garis tegak berarti 100&nbsp;kali lebih kental. Aspal itu cair, hanya saja 100 miliar kali lebih kental daripada air. [Sumber angka lainnya: OpenStax](https://openstax.org/books/college-physics-ap-courses-2e/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law)
:::

:::nyata
### Oli 10W-40
ikon: gir
Angka di depan W menunjukkan kekentalan saat mesin dingin, dan angka terakhir saat mesin panas. Oli mengencer kalau panas, jadi keduanya perlu diatur. [Sumber: Mobil](https://www.mobil.com/en/lubricants/for-personal-vehicles/auto-care/all-about-oil/ask-our-auto-experts/explaining-viscosity-designations)
### Lava kental, lava encer
ikon: api
Lava Hawaii encer dan mengalir jauh. Lava Merapi kental, menumpuk menjadi kubah di puncak, lalu runtuh menjadi awan panas. [Sumber: USGS](https://www.usgs.gov/center-news/volcano-watch-indonesia-pays-heavy-price-proximity-plate-boundary)
:::

:::info Catatan buku
Di halaman 105, lambang satuan viskositas tercetak sebagai huruf P dan I besar. Yang benar P dan l kecil, singkatan poiseuille. Satu poiseuille sama dengan 1 Pa·s.
:::

## Cek | Uji pemahamanmu

:::cek
Dua kaca mikroskop melekat oleh selapis tipis minyak. Cara paling ringan untuk melepasnya adalah …

- [ ] menggesernya secepat mungkin
- [ ] menekannya dulu supaya minyaknya makin tipis
- [x] menggesernya perlahan
- [ ] mendinginkannya dulu supaya minyaknya mengental

Petunjuk: Mana yang membuat $v$ kecil, $h$ besar, atau $\eta$ kecil?
Pembahasan: Gayanya sebanding dengan laju. Lapisan yang makin tipis atau minyak yang makin kental justru memperbesar gayanya.
:::

:::cek
Air di permukaan sungai mengalir 0,8 m/s. Air yang menyentuh dasar sungai bergerak …

- [x] hampir nol, karena menempel pada dasar
- [ ] 0,8 m/s juga
- [ ] lebih dari 0,8 m/s, karena tertekan air di atasnya
- [ ] berlawanan arah dengan air di permukaan

Petunjuk: Bandingkan dengan madu yang menyentuh pelat bawah.
Pembahasan: Lapisan yang menyentuh dasar ikut diam seperti dasarnya. Makin ke atas, lapisannya makin cepat.
:::

:::cek
Pelat ditarik di atas oli. Kalau lajunya dijadikan dua kali dan lapisan olinya setengah semula, gaya tariknya menjadi …

- [ ] tetap
- [ ] setengah kali
- [ ] dua kali
- [x] empat kali

Petunjuk: Hitung dulu pengaruh lajunya, lalu pengaruh tebalnya.
Pembahasan: Laju dua kali membuat gayanya dua kali. Lapisan setengahnya membuat gayanya dua kali lagi, jadi $2 \times 2 = 4$&nbsp;kali.
:::
