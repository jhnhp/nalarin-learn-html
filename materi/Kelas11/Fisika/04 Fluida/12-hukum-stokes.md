---
judul: Hukum Stokes dan Kecepatan Terminal
soal: 15 | 4, 12, 16 | 16
ringkas: Bola yang jatuh di cairan kental tidak terus makin cepat. Lajunya tetap setelah ketiga gayanya seimbang.
pola: sains
sampul: gambar/awan.webp
skrip: statis
---

## Masalah | Awan yang tidak jatuh

![Awan putih besar menggantung di atas sawah bertingkat. Seorang anak di pematang menengadah memandanginya](gambar/awan.webp)

Awan tersusun dari butir-butir air. Air ratusan kali lebih rapat daripada udara, dan seember air yang ditumpahkan langsung jatuh.

:::tanya
Mengapa awan tetap di atas sana?
:::

## Tebak dulu | Bola di tabung madu

:::tebak bola-madu
Bola baja dilepas di tabung tinggi berisi madu. Beberapa saat kemudian, lajunya …
- makin lama makin cepat
- makin lambat sampai berhenti
- * tetap
terbukti: Gesekan madu membesar bersama laju bola, sampai semua gaya pada bola seimbang.
meleset: Lajunya tetap. Gesekan madu membesar bersama laju bola, sampai semua gaya pada bola seimbang.
:::

## Simulasi | Jatuhkan bola di cairan kental

:::alat jatuh Tiga gaya dan satu grafik
Jatuhkan bolanya. Bandingkan panah merah dengan bentuk grafiknya.
misi: seimbang | Jatuhkan bola 3 mm di gliserin. Apa yang terjadi saat percepatannya habis?
misi: empat | Jatuhkan bola 1,5 mm, lalu cari bola yang laju akhirnya empat kali lipat
misi: kental | Buat bola 3 mm turun lebih pelan dari 3 cm/s
:::

## Konsep dan contoh | Gesekan yang tumbuh bersama laju

:::svg gambar/gaya-stokes.svg
Garis putus-putus setinggi panjang panah berat. Saat apung dan gesek bersama-sama mencapainya, lajunya tetap.
:::

Laju tetap itu disebut **kecepatan terminal**.

:::rumus Hukum Stokes
$$F = 6\pi \eta r v$$
$$v_t = \frac{2 r^2 g (\rho_b - \rho_f)}{9\eta}$$

$F$ gaya geseknya dan $v_t$ kecepatan terminalnya. $r$ jari-jari bola, $\rho_b$ massa jenis bola, dan $\rho_f$ massa jenis fluida. Keduanya berlaku untuk bola kecil yang jatuh pelan.
:::

:::contoh Butir air di awan
Sebuah butir awan berjari-jari 0,01 mm. Massa jenis udara 1,2 kg/m³ dan viskositasnya $1,8 \times 10^{-5}$ Pa·s. Berapa kecepatan terminalnya?

1. $r = 0,01$ mm $= 10^{-5}$ m. Massa jenis udara kecil sekali, jadi $\rho_b - \rho_f \approx 1000$ kg/m³.
2. $v_t = \frac{2 \times (10^{-5})^2 \times 10 \times 1000}{9 \times 1,8 \times 10^{-5}} \approx 0,012$ m/s.

Jawaban: 1,2 cm/s. Udara yang naik lebih cepat dari itu sudah menahannya di atas. [Sumber: Practical Meteorology](https://geo.libretexts.org/Bookshelves/Meteorology_and_Climate_Science/Practical_Meteorology_(Stull)/07%3A_Precipitation_Processes/7.06%3A_Collision_and_Collection)
:::

:::bertahap
### Gesekan gliserin
Bola berjari-jari 1 mm bergerak 0,01 m/s di gliserin, $\eta = 1,5$ Pa·s. Berapa gaya geseknya?
1. $r = 1$ mm $= 0,001$ m.
2. $6\pi\eta \approx 6 \times 3,14 \times 1,5 \approx 28,3$.
3. $F = 28,3 \times 0,001 \times 0,01 = 2,83 \times 10^{-4}$ N.
### Bola yang lebih besar
Bola 1 mm turun 0,4 cm/s. Bola 3 mm dari bahan yang sama dijatuhkan di cairan yang sama.
1. Jari-jarinya 3&nbsp;kali, jadi $r^2$ menjadi [[9]]&nbsp;kali.
2. Kecepatan terminalnya $9 \times 0,4 =$ [[3,6]] cm/s.
### Mengukur kekentalan sampo
Manik kaca berjari-jari 3 mm, 2.500 kg/m³, turun tetap 1 cm/s di dalam sampo, 1.000 kg/m³. Berapa viskositas samponya?
jawab: 3
satuan: Pa·s
keliru: 5 | Gaya apungnya belum dihitung. Kurangi dulu massa jenis manik dengan massa jenis sampo.
keliru: 0,03 | Lajunya masih dalam cm/s. Ubah ke m/s.
bahas: $\eta = \frac{2 r^2 g (\rho_b - \rho_f)}{9 v_t} = \frac{2 \times 0,003^2 \times 10 \times 1500}{9 \times 0,01} = 3$, jadi viskositas samponya 3 Pa·s.
:::

## Di dunia nyata | Yang jatuh dengan laju tetap

:::nyata
### Penerjun payung
ikon: awan-matahari
Sebelum payungnya terbuka, penerjun jatuh sekitar 55 m/s, hampir 200 km/jam. Payung memperbesar hambatan udara, jadi kecepatan terminalnya turun drastis. [Sumber: Wikipedia](https://en.wikipedia.org/wiki/Terminal_velocity)
### Asap di dalam kamar
ikon: paru
Menurut rumus Stokes, butir asap 2,5 mikrometer hanya turun 0,2 mm/s. Dari ketinggian 2 m, ia butuh hampir 3 jam untuk sampai ke lantai.
:::

:::info Catatan buku
Soal di halaman 105 memakai tetes air berjari-jari 0,1 mm. Rumus Stokes hanya cocok untuk butir air di bawah 0,04 mm. Hasil hitungannya, 1,2 m/s, lebih cepat daripada jatuhnya yang sebenarnya.
:::

## Cek | Uji pemahamanmu

:::cek
Penerjun dan payungnya seberat 900 N turun dengan laju tetap 5 m/s. Gaya hambat udaranya …

- [ ] lebih kecil dari 900 N, karena ia masih turun
- [x] 900 N
- [ ] lebih besar dari 900 N, karena payungnya lebar
- [ ] nol, karena lajunya tetap

Petunjuk: Kalau lajunya tetap, berapa gaya totalnya?
Pembahasan: Laju tetap berarti gaya-gayanya seimbang. Hambatan udara sebesar beratnya, tetapi arahnya ke atas.
:::

:::cek
Minyak dihangatkan sampai kekentalannya tinggal setengah. Bola yang sama lalu dijatuhkan lagi. Kecepatan terminalnya menjadi …

- [ ] setengah kali
- [ ] tetap sama
- [x] dua kali
- [ ] empat kali

Petunjuk: Di rumus $v_t$, $\eta$ ada di bawah garis pecahan.
Pembahasan: Kecepatan terminal berbanding terbalik dengan viskositas. Kekentalan setengahnya membuat lajunya dua kali.
:::

:::cek
Gelembung udara naik pelan di dalam madu. Gaya gesek madu pada gelembung itu …

- [x] ke bawah
- [ ] ke atas, membantu gaya apung
- [ ] ke segala arah, seperti tekanan
- [ ] nol, karena udaranya ringan

Petunjuk: Gaya gesek selalu melawan arah gerak.
Pembahasan: Gelembungnya naik, jadi geseknya ke bawah. Saat lajunya tetap, gesek ditambah berat gelembung sama dengan gaya apung.
:::
