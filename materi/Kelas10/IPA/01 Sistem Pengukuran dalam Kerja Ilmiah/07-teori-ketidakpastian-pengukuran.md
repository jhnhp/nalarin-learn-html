---
judul: Ketidakpastian
soal: 6, 8, 15
ringkas: Ukur waktu satu ayunan lima kali dengan jarimu sendiri. Hasilnya tidak akan sama persis.
pola: sains
sampul: gambar/bandul.webp
skrip: ukur
---
## Masalah | Tidak pernah tepat sama

![Bandul merah berayun di statif, dengan stopwatch di depannya](gambar/bandul.webp "Ilustrasi. Bayangan merahnya menunjukkan lintasan bandul.")

Kamu mengukur waktu ayunan bandul dua kali. Yang pertama 1,83 s, yang kedua 1,76 s. Bandulnya tidak berubah.

:::tanya
Hasil mana yang ditulis di laporan?
:::

## Tebak dulu | Setengah dari yang terkecil

:::tebak setengah-skala
Jarak dua garis terdekat di sebuah termometer 2 °C. Untuk sekali baca, seberapa jauh hasilmu bisa meleset?
- * Sekitar 1 °C
- Sekitar 2 °C
- Tidak mungkin meleset
terbukti: Kamu bisa memilih garis yang paling dekat, jadi melesetnya paling banyak setengah jarak antargaris.
meleset: Kamu selalu bisa memilih garis yang paling dekat. Jadi melesetnya paling banyak setengah jarak antargaris, yaitu 1 °C.
:::

## Simulasi | Jadi pengukur waktu

:::alat stopwatch Ukur satu ayunan
Tekan Mulai saat bandul di garis putus-putus, lalu Berhenti saat bandul kembali ke sana.
misi: lima | Kumpulkan paling sedikit lima data
misi: rapat | Dengan lima data atau lebih, buat ketidakpastiannya paling besar 0,05 s
:::

## Konsep dan contoh | Hasil ukur punya rentang

Hasil ukur ditulis $x \pm \Delta x$. Tulisan (12,0 ± 0,5) cm berarti panjangnya diperkirakan antara 11,5 cm dan 12,5 cm.

:::rumus Sekali mengukur
$$\Delta x = \frac12 \times \text{skala terkecil}$$
:::

:::contoh
Silinder ukur punya skala terkecil 2 mL. Meniskusnya tepat di garis 46 mL. Tulis hasilnya.

1. Ketidakpastian: $\Delta x = \frac12 \times 2 = 1$ mL.
2. Banyak angka di belakang koma disamakan: keduanya tanpa koma.

Jawaban: (46 ± 1) mL
:::

### Mengukur berulang

Kalau diukur $N$ kali, yang ditulis rata-ratanya. Ketidakpastiannya dihitung dari sebaran data:

:::rumus Berulang kali mengukur
$$\Delta x = \frac{1}{N}\sqrt{\frac{N\Sigma x^2 - (\Sigma x)^2}{N - 1}}$$

$\Sigma x^2$ jumlah kuadrat data, dan $(\Sigma x)^2$ kuadrat dari jumlah data.
:::

:::contoh
Panjang daun diukur lima kali: 4,1; 4,3; 4,2; 4,4; dan 4,0 cm. Tulis hasilnya.

1. Jumlah data: $\Sigma x = 21,0$, jadi rata-ratanya $21,0 : 5 = 4,2$ cm.
2. Jumlah kuadrat: $\Sigma x^2 = 88,30$.
3. Isi akarnya: $\dfrac{5 \times 88,30 - 21,0^2}{4} = \dfrac{0,5}{4} = 0,125$.
4. $\Delta x = \frac15 \sqrt{0,125} \approx 0,07$ cm.

Jawaban: (4,20 ± 0,07) cm
:::

Rata-rata dan ketidakpastiannya ditulis dengan banyak angka di belakang koma yang sama.

### Seberapa besar dibandingkan hasilnya?

Ketidakpastian relatif adalah $\dfrac{\Delta x}{x} \times 100\%$. Pada daun tadi $0,07 : 4,2 \approx 0,017$, atau kira-kira 1,7%. Buku memakai patokan ini:

| Ketidakpastian relatif | Angka penting |
|:--:|:--:|
| sekitar 10% | 2 |
| sekitar 1% | 3 |
| sekitar 0,1% | 4 |

:::info Catatan buku
Halaman 16 menulis hasil mikrometer (16,94 ± 0,01) cm. Satuannya seharusnya mm. Skala terkecilnya 0,01 mm, jadi menurut rumus di atas ketidakpastiannya 0,005 mm.
:::

## Cek | Uji pemahamanmu

:::cek
Neraca pegas punya skala terkecil 0,2 N. Ketidakpastian untuk sekali baca adalah …

- [ ] 0,02 N
- [x] 0,1 N
- [ ] 0,2 N
- [ ] 0,4 N

Petunjuk: Ambil setengah dari skala terkecil.
Pembahasan: $\frac12 \times 0,2 = 0,1$ N.
:::

:::cek
Tebal buku diukur berulang. Rata-ratanya 2,4 cm, dan ketidakpastiannya 0,05 cm. Penulisan yang tepat adalah …

- [ ] (2,4 ± 0,05) cm
- [ ] (2,4 ± 0,1) cm
- [x] (2,40 ± 0,05) cm
- [ ] (2,400 ± 0,05) cm

Petunjuk: Samakan banyak angka di belakang komanya.
Pembahasan: Ketidakpastiannya punya dua angka di belakang koma, jadi rata-ratanya juga ditulis dua angka: 2,40.
:::

:::cek
Tiga data waktu: 2,0 s; 2,2 s; dan 2,4 s, dengan $\Sigma x^2 = 14,60$. Nilai $\Delta x$ kira-kira …

- [x] 0,12 s
- [ ] 0,20 s
- [ ] 0,35 s
- [ ] 0,40 s

Petunjuk: $\Sigma x = 6,6$ dan $N = 3$. Jangan lupa membagi akarnya dengan $N$.
Pembahasan: $3 \times 14,60 - 6,6^2 = 0,24$. Dibagi 2 menjadi 0,12, akarnya kira-kira 0,346, lalu dibagi 3 menjadi 0,12. Jawaban 0,35 muncul kalau pembagian terakhir terlupa.
:::
