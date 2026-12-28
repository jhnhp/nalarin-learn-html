---
judul: Fluida Ideal dan Kontinuitas
soal: 4, 5, 13 | 5 | 5
ringkas: Air yang masuk ke pipa sama banyak dengan yang keluar. Karena itu air mengalir lebih cepat di bagian yang sempit.
pola: sains
sampul: gambar/selang.webp
skrip: dinamis
---

## Masalah | Jempol di ujung selang

![Jempol menutup separuh ujung selang. Airnya menyemprot jauh melewati halaman sampai ke pot bunga](gambar/selang.webp)

Keran tidak diputar dan selangnya masih sama. Begitu ujungnya ditekan jempol, air menyemprot jauh sampai ke pot bunga.

:::tanya
Mengapa air keluar lebih cepat dari lubang yang lebih sempit?
:::

## Tebak dulu | Sungai masuk ke ngarai

:::tebak ngarai
Sungai yang lebar masuk ke ngarai yang sempit. Banyaknya air yang lewat tiap detik di ngarai …
- lebih sedikit, karena jalannya sempit
- * sama dengan di bagian yang lebar
- lebih banyak, karena arusnya deras
terbukti: Air tidak menumpuk dan tidak hilang di jalan. Yang berubah hanya lajunya.
meleset: Sama banyak. Air tidak menumpuk dan tidak hilang di jalan. Yang berubah hanya lajunya.
:::

## Simulasi | Sempitkan pipanya

:::alat pipa Garis tinta di dalam pipa
Garis tinta dilepas setiap selang waktu yang sama. Jadi, volume air di antara dua garis selalu sama.
misi: tiga | Buat air di kanan tiga kali lebih cepat daripada di kiri
misi: debit | Alirkan 0,9 liter air tiap detik
misi: pelan | Buat air di kanan lebih lambat daripada di kiri
:::

## Konsep dan contoh | Volume yang sama tiap detik

:::svg gambar/silinder-air.svg
Selama waktu $t$, volume air yang maju di kedua bagian sama: $A_1 v_1 t = A_2 v_2 t$.
:::

:::rumus Debit dan persamaan kontinuitas
$$Q = \frac{V}{t} = A v$$
$$A_1 v_1 = A_2 v_2$$

$Q$ debit, yaitu volume fluida yang lewat tiap detik (m³/s). $A$ luas penampang dan $v$ laju atau kelajuan fluida. Persamaan kedua juga disebut **asas kontinuitas**.
:::

Rumus ini, dan hukum Bernoulli di pelajaran berikutnya, memakai **fluida ideal**: fluida yang disederhanakan dengan empat sifat.

:::svg gambar/fluida-ideal.svg
Air yang mengalir pelan hampir memenuhi keempat sifat ini.
:::

:::contoh Ember di bawah keran
Ember 10 L penuh dalam 25&nbsp;detik. Luas mulut kerannya 2 cm². Berapa laju air yang keluar?

1. $Q = \frac{10}{25} = 0,4$ L/s, atau $4 \times 10^{-4}$ m³/s.
2. $A = 2$ cm² $= 2 \times 10^{-4}$ m².
3. $v = \frac{Q}{A} = \frac{4 \times 10^{-4}}{2 \times 10^{-4}} = 2$ m/s.

Jawaban: 2 m/s
:::

:::bertahap
### Pipa yang menyempit
Air mengalir 0,6 m/s di pipa 10 cm², lalu masuk ke pipa 4 cm². Berapa lajunya di sana?
1. $A_1 v_1 = A_2 v_2$, jadi $10 \times 0,6 = 4 \times v_2$.
2. $v_2 = \frac{6}{4} = 1,5$ m/s.
### Nozel selang
Diameter selang 2 cm, dan diameter nozelnya 0,5 cm. Laju air di dalam selang 0,5 m/s.
1. Diameternya 4&nbsp;kali lebih kecil, jadi luasnya [[16]]&nbsp;kali lebih kecil.
2. Laju air di nozel $16 \times 0,5 =$ [[8]] m/s.
### Satu pipa menjadi dua
Air mengalir 1 m/s di pipa 6 cm². Pipa itu bercabang menjadi dua pipa yang masing-masing 2 cm². Berapa laju air di tiap cabang?
jawab: 1,5
satuan: m/s
keliru: 3 | Itu kalau cabangnya hanya satu. Jumlahkan dulu luas kedua cabang.
bahas: Luas kedua cabang $2 \times 2 = 4$ cm². Jadi $6 \times 1 = 4 \times v$, dan $v = 1,5$ m/s.
:::

## Di dunia nyata | Sempit belum tentu cepat

:::nyata
### Air keran yang meramping
ikon: tetes
Makin ke bawah, air yang jatuh makin cepat, sedangkan debitnya tetap. Karena itu alirannya makin ramping.
### Darah di pembuluh tersempit
ikon: jantung
Darah mengalir 30 cm/s di aorta, tetapi hanya 0,026 cm/s di kapiler yang sangat sempit. Kapiler luar biasa banyak, jadi luas totalnya jauh melebihi aorta. [Sumber: OpenStax](https://openstax.org/books/biology-2e/pages/40-4-blood-flow-and-blood-pressure-regulation)
:::

:::info Catatan buku
Gambar 4.20 dan 4.21 di halaman 107 dan 108 berjudul "Prinsip Bernoulli", padahal isinya persamaan kontinuitas. Di halaman 109, volume air tertulis 400 cm². Yang benar 400 cm³.
:::

## Cek | Uji pemahamanmu

:::cek
Sebuah sungai melebar, sehingga luas penampang airnya dua kali semula. Debitnya tetap. Laju airnya menjadi …

- [ ] dua kali
- [ ] tetap
- [ ] empat kali
- [x] setengah kali

Petunjuk: Hasil kali luas dan lajunya harus tetap.
Pembahasan: Luasnya dua kali, jadi lajunya setengah kali. Hasil kali keduanya, yaitu debit, tetap sama.
:::

:::cek
Madu tidak bisa dianggap fluida ideal, karena …

- [x] viskositasnya besar
- [ ] volumenya tetap saat ditekan
- [ ] massa jenisnya lebih besar daripada air
- [ ] lajunya di satu titik tidak berubah

Petunjuk: Lihat lagi keempat sifat fluida ideal. Mana yang dilanggar madu?
Pembahasan: Viskositas fluida ideal nol, sedangkan madu sangat kental. Volume yang tetap dan aliran tunak justru sifat fluida ideal.
:::

:::cek
Selang mengisi ember dalam 20&nbsp;detik. Ujungnya lalu disempitkan sampai air keluar dua kali lebih cepat, dengan debit yang tetap. Ember yang sama penuh dalam …

- [ ] 5&nbsp;detik
- [ ] 10&nbsp;detik
- [x] 20&nbsp;detik
- [ ] 40&nbsp;detik

Petunjuk: Berapa liter air yang keluar tiap detik?
Pembahasan: Debitnya tetap, jadi volume air tiap detiknya sama. Airnya lebih cepat, tetapi lubangnya lebih sempit.
:::
