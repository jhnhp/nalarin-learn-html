---
judul: Venturimeter dan Tabung Pitot
soal: | 18, 19 | 14, 19
ringkas: Selisih tinggi air di dua tabung cukup untuk mengetahui laju air di dalam pipa, bahkan laju pesawat.
pola: sains
sampul: gambar/pitot.webp
skrip: dinamis
---

## Masalah | Pita merah di hidung pesawat

![Petugas darat hendak menarik pita merah dari tabung kecil di hidung pesawat bermesin dua](gambar/pitot.webp)

Pita ini wajib dilepas sebelum terbang. Kalau tidak, pilot tidak bisa mengetahui laju pesawatnya.

:::tanya
Bagaimana sebuah lubang kecil bisa mengukur laju?
:::

## Tebak dulu | Laju menjadi dua kali

:::tebak selisih-venturi
Air mengalir di pipa yang menyempit di tengah. Air di tabung bagian lebar lebih tinggi 5 cm daripada di tabung bagian sempit. Kalau lajunya menjadi dua kali, selisihnya menjadi …
- 5 cm
- 10 cm
- * 20 cm
terbukti: Laju dua kali membuat selisihnya empat kali, karena yang berperan adalah kuadrat lajunya.
meleset: Selisihnya menjadi 20 cm. Laju dua kali membuat selisihnya empat kali, karena yang berperan adalah kuadrat lajunya.
:::

## Simulasi | Mengukur air tanpa melihatnya

:::alat venturi Venturimeter
Geser lajunya dan baca selisih tinggi airnya. Setiap hasil menjadi titik di grafik.
misi: dua | Buat lajunya dua kali. Selisihnya menjadi berapa kali?
misi: sempit | Sempitkan lehernya tanpa mengubah laju
misi: rahasia | Temukan laju aliran rahasia dari selisih tingginya
:::

:::alat pitot Tabung Pitot
Lubang depan menghadap angin, lubang samping tidak. Keduanya tersambung ke pipa U.
misi: rata | Buat kedua permukaan airnya sama tinggi
misi: sepuluh | Cari laju terkecil yang membuat selisihnya lebih dari 10 cm
misi: sumbat | Sumbat lubang depannya, lalu ubah lajunya. Apa kata penunjuknya?
:::

## Konsep dan contoh | Dari selisih tinggi menjadi laju

:::svg gambar/venturi.svg
$h$ menunjukkan selisih tekanan antara bagian lebar dan leher.
:::

:::rumus Laju di venturimeter
$$v_1 = \sqrt{\frac{2gh}{(A_1/A_2)^2 - 1}}$$

$A_1$ luas bagian lebar, $A_2$ luas leher, dan $v_1$ laju di bagian lebar.
:::

:::svg gambar/pitot.svg
Di lubang depan udara berhenti, di lubang samping udara tetap lewat.
:::

:::rumus Laju pada tabung Pitot
$$v = \sqrt{\frac{2\rho_c g h}{\rho}}$$

$\rho_c$ massa jenis cairan di pipa U, dan $\rho$ massa jenis udara.
:::

:::info Dari mana rumusnya?
Keduanya dari persamaan Bernoulli mendatar. Di venturimeter, $\rho g h = \frac{1}{2}\rho(v_2^2 - v_1^2)$ dan $v_2 = \frac{A_1}{A_2}v_1$. Di tabung Pitot, $\rho_c g h = \frac{1}{2}\rho v^2$, karena udara di lubang depan diam.
:::

:::contoh Leher sepertiga pipa
Luas pipa 3&nbsp;kali luas lehernya. Selisih tinggi airnya 10 cm. Berapa laju air di bagian lebar?

1. Ubah satuannya: $h = 0,1$ m.
2. Penyebutnya $3^2 - 1 = 8$.
3. $v_1 = \sqrt{\frac{2 \times 10 \times 0,1}{8}} = \sqrt{0,25} = 0,5$ m/s.

Jawaban: 0,5 m/s
:::

:::bertahap
### Leher setengah pipa
Luas pipa 2&nbsp;kali luas lehernya, dan selisih tinggi airnya 60 cm. Berapa laju di bagian lebar?
1. Penyebutnya $2^2 - 1 = 3$.
2. $v_1 = \sqrt{\frac{2 \times 10 \times 0,6}{3}} = \sqrt{4}$, jadi $v_1 = 2$ m/s.
### Tabung Pitot berisi air
Selisih tinggi airnya 9,6 cm, dan massa jenis udaranya 1,2 kg/m³.
1. $2\rho_c g h = 2 \times 1000 \times 10 \times 0,096 =$ [[1920]]
2. $v = \sqrt{\frac{1920}{1,2}} =$ [[40]] m/s
### Tabung Pitot berisi alkohol
Massa jenis alkoholnya 800 kg/m³ dan selisih tingginya 27 cm. Massa jenis udaranya 1,2 kg/m³. Berapa laju udaranya?
jawab: 60
satuan: m/s
keliru: 600 | Ubah dulu 27 cm menjadi 0,27 m.
keliru: 42,4 | Masih ada angka 2 di dalam akarnya.
keliru: 3600 | Itu baru $v^2$. Tarik akarnya.
bahas: $2\rho_c g h = 2 \times 800 \times 10 \times 0,27 = 4320$. Jadi $v = \sqrt{\frac{4320}{1,2}} = \sqrt{3600} = 60$ m/s.
:::

## Di dunia nyata | Leher sempit dan lubang kecil

:::nyata
### Tabung yang tersumbat es
ikon: salju
Tahun 2009, kristal es menyumbat tabung Pitot pesawat Air&nbsp;France&nbsp;447 di atas Samudra Atlantik. Angka lajunya menjadi salah dan autopilotnya mati, lalu pesawat itu jatuh. [Sumber:&nbsp;NPR](https://www.npr.org/sections/thetwo-way/2012/07/05/156303873/crash-report-confirm-air-france-447-crashed-due-to-faulty-sensors-pilot-error)
### Karburator motor
ikon: gir
Udara dipercepat di leher karburator, jadi tekanannya turun. Bensin pun naik dari mangkuknya dan bercampur dengan udara.
:::

:::info Catatan buku
Buku tidak membahas kedua alat ini. Kamu tidak perlu teori baru, cukup persamaan Bernoulli dan kontinuitas.
:::

## Cek | Uji pemahamanmu

:::cek
Selisih tinggi air di sebuah venturimeter menjadi empat kali semula. Laju airnya menjadi …

- [x] dua kali semula
- [ ] empat kali semula
- [ ] delapan kali semula
- [ ] enam belas kali semula

Petunjuk: Laju sebanding dengan $\sqrt{h}$.
Pembahasan: $\sqrt{4} = 2$, jadi lajunya dua kali semula.
:::

:::cek
Mengapa tekanan di lubang depan tabung Pitot lebih besar daripada di lubang sampingnya?

- [ ] Lubang depannya lebih sempit.
- [ ] Udara di lubang depan lebih dingin.
- [x] Udara berhenti di lubang depan.
- [ ] Udara di lubang depan lebih cepat.

Petunjuk: Lihat garis aliran yang menuju lubang depan.
Pembahasan: Energi gerak udara yang berhenti berubah menjadi tekanan. Di lubang samping, udaranya tetap bergerak.
:::

:::cek
Dua venturimeter sama besar dialiri air dengan laju yang sama. Leher venturimeter P lebih sempit daripada leher Q. Selisih tinggi airnya …

- [ ] sama
- [x] lebih besar di P
- [ ] lebih besar di Q
- [ ] nol di keduanya

Petunjuk: Di leher mana airnya lebih cepat?
Pembahasan: Air di leher P lebih cepat, jadi tekanannya lebih kecil dan selisih tingginya lebih besar.
:::
