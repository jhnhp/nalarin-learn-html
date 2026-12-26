---
judul: Kelajuan dan Kecepatan Rata-Rata
soal: 3 | 20 | 1, 7
ringkas: Berangkat pelan dan pulang kencang. Rata-ratanya ternyata lebih dekat ke yang pelan.
pola: sains
sampul: gambar/tol-macet.webp
skrip: kinematika
---

## Masalah | Berangkat macet, pulang lancar

![Jalan tol dengan lajur kiri yang padat dan lajur kanan yang hampir kosong](gambar/tol-macet.webp)

Jarak dari rumah ke kota 60 km. Berangkatnya macet, jadi mobil hanya melaju 30 km/jam. Pulangnya jalan kosong, dan mobil melaju 90 km/jam.

:::tebak rata-tol
Berapa kelajuan rata-ratanya untuk pulang-pergi?
- 60 km/jam
- Lebih dari 60 km/jam
- * Kurang dari 60 km/jam
terbukti: Tepatnya 45 km/jam. Mobil itu lebih lama berada di kelajuan yang rendah.
meleset: Hasilnya hanya 45 km/jam. Lihat batang waktunya di simulasi.
:::

## Simulasi | Batang jarak dan batang waktu

:::alat pulang-pergi Rumah ke kota, 60 km sekali jalan
Atur kedua kelajuannya, tebak rata-ratanya, lalu jalankan.
misi: macet | Berangkat 30 km/jam dan pulang 90 km/jam
misi: sama | Buat rata-ratanya 72 km/jam dengan dua kelajuan yang berbeda
misi: mentok | Berangkat 30 km/jam, lalu pulang secepat mungkin. Apakah rata-ratanya sampai 60 km/jam?
:::

## Konsep dan contoh | Jumlahkan dulu, baru bagi

Jarak berangkat dan pulang sama, tetapi waktunya tidak. Jadi, rata-ratanya dihitung dari jarak total dan waktu total.

:::rumus Kelajuan dan kecepatan rata-rata
$$\text{kelajuan rata-rata} = \frac{\text{jarak total}}{\text{waktu total}}$$
$$\vec{v}_{\text{rata-rata}} = \frac{\Delta\vec{r}}{\Delta t}$$
- $\Delta\vec{r}$: perpindahan (m)
- $\Delta t$: selang waktunya (s)
:::

**Kelajuan** adalah skalar. **Kecepatan** adalah vektor yang searah dengan perpindahannya. Mobil tadi pulang ke rumah, jadi perpindahannya nol, dan kecepatan rata-ratanya juga nol.

:::svg gambar/kecepatan-rata.svg
Panah kecepatan rata-rata searah dengan perpindahan, bukan dengan jalannya.
:::

:::bertahap
### Bus sekolah
Sebuah bus sekolah melaju 6 km ke utara, lalu 8 km ke timur, dalam 30 menit. Berapa kelajuan dan besar kecepatan rata-ratanya?
1. Waktunya $\frac{30}{60} = 0,5$ jam.
2. Jaraknya $6 + 8 = 14$ km, jadi kelajuannya $\frac{14}{0,5} = 28$ km/jam.
3. Perpindahannya $\sqrt{6^2 + 8^2} = 10$ km, jadi kecepatannya $\frac{10}{0,5} = 20$ km/jam.
### Berbalik arah
Sebuah perahu nelayan melaju 5 km ke utara, lalu 2 km ke selatan, dalam 0,5 jam.
1. Jaraknya [[7]] km, jadi kelajuan rata-ratanya [[14]] km/jam.
2. Perpindahannya [[3]] km ke utara, jadi kecepatan rata-ratanya [[6]] km/jam ke utara.
### Posisi dalam rumus
Posisi drone $\vec{r} = 5t\hat{i} + 3t^2\hat{j}$, dengan $r$ dalam meter dan $t$ dalam sekon. Berapa besar kecepatan rata-ratanya dari $t = 0$ sampai $t = 4$ s?
jawab: 13
satuan: m/s
keliru: 52 | Itu besar perpindahannya. Bagi dengan waktunya, yaitu 4 s.
keliru: 17 | Kedua komponennya tegak lurus, jadi pakai Pythagoras.
bahas: Saat $t = 4$ s posisinya $20\hat{i} + 48\hat{j}$. Dibagi 4 menjadi $5\hat{i} + 12\hat{j}$, jadi besarnya $\sqrt{5^2 + 12^2} = 13$ m/s.
:::

:::info Catatan buku
Di Gambar 2.9 (halaman 34), angka 10 dan 14 tertulis dua kali di sumbu waktu. Yang kedua seharusnya 18 dan 22.
:::

## Di dunia nyata | Rata-rata di mana-mana

:::nyata
### *Pace* di aplikasi lari
ikon: jam
*Pace* 6 menit per kilometer berarti 10 km dalam satu jam. Itu kelajuan rata-rata yang ditulis terbalik: waktu dibagi jarak.
### Batas kecepatan
ikon: spidometer
Di jalan bebas hambatan batasnya [paling tinggi 100 km/jam](https://indonesiabaik.id/infografis/berapa-batas-kecepatan-berkendara-di-jalan). Rata-rata perjalananmu hampir selalu di bawah angka tertinggi di spidometer, karena ada saat-saat kamu pelan atau berhenti.
:::

## Cek | Uji pemahamanmu

:::cek
Seseorang berlari 3 km dengan kelajuan 6 km/jam, lalu 3 km lagi dengan kelajuan 12 km/jam. Kelajuan rata-ratanya …

- [ ] 9 km/jam
- [x] 8 km/jam
- [ ] 18 km/jam
- [ ] 6 km/jam

Petunjuk: Berapa lama masing-masing bagiannya?
Pembahasan: Waktunya $\frac36 + \frac{3}{12} = 0,75$ jam untuk 6 km, jadi $\frac{6}{0,75} = 8$ km/jam. Nilai 9 km/jam hanya merata-ratakan kedua angkanya.
:::

:::cek
Seorang perenang menempuh kolam 50 m, lalu kembali ke ujung semula. Waktunya 80 s. Kelajuan dan kecepatan rata-ratanya adalah …

- [x] 1,25 m/s dan 0 m/s
- [ ] 0 m/s dan 1,25 m/s
- [ ] 1,25 m/s dan 1,25 m/s
- [ ] 0,625 m/s dan 0 m/s

Petunjuk: Bandingkan jaraknya dengan perpindahannya.
Pembahasan: Jaraknya 100 m, jadi kelajuannya $\frac{100}{80} = 1,25$ m/s. Perpindahannya nol, jadi kecepatannya 0 m/s.
:::

:::cek
Posisi sebuah mobil mainan $(9\hat{i} - 4\hat{j})$ m saat $t = 2$ s dan $(\hat{i} + 8\hat{j})$ m saat $t = 6$ s. Kecepatan rata-ratanya …

- [ ] $(2\hat{i} - 3\hat{j})$ m/s
- [ ] $(-8\hat{i} + 12\hat{j})$ m/s
- [x] $(-2\hat{i} + 3\hat{j})$ m/s
- [ ] $(2,5\hat{i} + \hat{j})$ m/s

Petunjuk: Posisi akhir dikurangi posisi awal, lalu dibagi selang waktunya.
Pembahasan: Perpindahannya $-8\hat{i} + 12\hat{j}$ selama $6 - 2 = 4$ s, jadi kecepatannya $(-2\hat{i} + 3\hat{j})$ m/s.
:::
