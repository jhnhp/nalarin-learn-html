---
judul: Bunga dan Penyusutan
soal: 11, 12, 13, 19, 20
ringkas: Dua tabungan dengan bunga yang sama-sama 6%. Setelah 30 tahun, selisihnya hampir tiga kali uang awalnya.
pola: matematika
sampul: gambar/dua-tabungan.webp
skrip: barisan
---

## Teka-teki | Dua cara bertambah

![Dua baris tumpukan koin: baris depan bertambah sama banyak, baris belakang bertambah makin banyak](gambar/dua-tabungan.webp)

Baris depan bertambah 2 keping terus. Baris belakang dikali kira-kira 1,5 terus.

:::tanya
Mana yang seperti barisan aritmetika, dan mana yang geometri?
:::

## Cari polanya | Tunggal dan majemuk

:::alat bunga Bandingkan dua tabungan
Garis biru bunga tunggal, garis jingga bunga majemuk.
misi: sama | Cari waktu saat kedua tabungan masih sama besar
misi: dua | Dengan bunga 6%, cari tahun pertama tabungan majemuk melewati dua kali lipat
misi: jauh | Buat selisih keduanya lebih dari dua juta rupiah
:::

## Kenapa begitu | Bunga dari mana?

**Bunga tunggal** selalu dihitung dari uang awal, jadi tambahannya tetap. **Bunga majemuk** dihitung dari uang yang sudah bertambah, jadi bunganya ikut berbunga.

## Rumus dan syaratnya | Tambah atau kali

:::rumus Uang setelah n tahun
$$\text{Tunggal: } M_n = M(1 + n \times i)$$
$$\text{Majemuk: } M_n = M(1 + i)^n$$

$M$ uang awal, dan $i$ bunga per tahun dalam desimal.
:::

| Yang dihitung | Pengalinya setiap tahun |
|---|:--:|
| Bunga majemuk 7% | 1,07 |
| Penduduk bertambah 3% | 1,03 |
| Nilai barang susut 25% | 0,75 |

## Contoh bertahap | Baca kata kuncinya

:::bertahap
### Tunggal dan majemuk
Uang Rp4.000.000 disimpan 2 tahun dengan bunga 10%. Bandingkan kedua caranya.
1. Tunggal: $4.000.000 \times (1 + 2 \times 0,1) = 4.800.000$.
2. Majemuk: $4.000.000 \times 1,1^2 = 4.840.000$.
3. Selisihnya Rp40.000, yaitu bunga dari bunga tahun pertama.
### Penduduk desa
Penduduk 50.000 jiwa bertambah 4% per tahun.
1. Pengalinya [[1,04]].
2. Setelah 1 tahun: [[52000]] jiwa.
3. Setelah 2 tahun: [[54080]] jiwa.
### Motor bekas
Motor seharga 24 juta rupiah susut 25% per tahun. Setelah berapa tahun harganya pertama kali di bawah 8 juta?
jawab: 4
satuan: tahun
keliru: 3 | Setelah 3 tahun masih 10,125 juta.
keliru: 2,7 | Susutnya bukan 6 juta setiap tahun, karena dihitung dari nilai yang sudah turun.
bahas: Urutannya 18, lalu 13,5, lalu 10,125, lalu kira-kira 7,6 juta. Jadi setelah 4 tahun.
:::

:::nyata
### Pinjaman juga berlipat
ikon: bank
Utang dengan bunga 10% per bulan yang tidak dibayar menjadi $1,1^{12} \approx 3,1$ kali semula dalam setahun. Sebelum meminjam, tanyakan dulu apakah bunganya per bulan atau per tahun.
:::

:::info Catatan buku
Tabel di halaman 65 menulis bunga $50\%$. Yang benar $5\%$, karena $5\% \times 1.000.000 = 50.000$.
:::

## Jebakan umum | Persen yang salah pakai

:::jebakan
### Majemuk dihitung seperti tunggal
salah: Majemuk 5% selama 10 tahun menjadi 1,5 kali, dari $1 + 10 \times 0,05$
benar: Majemuk 5% selama 10 tahun menjadi $1,05^{10} \approx 1,63$ kali
### Naik lalu turun dikira kembali
salah: Naik 20% lalu turun 20% kembali ke semula
benar: $1,2 \times 0,8 = 0,96$, jadi tersisa 96%
:::

## Cek | Uji pemahamanmu

:::cek
Uang Rp3.000.000 mendapat bunga tunggal 4% per tahun. Saldo setelah 5 tahun adalah …

- [x] Rp3.600.000
- [ ] Rp3.120.000
- [ ] Rp3.649.959
- [ ] Rp600.000

Petunjuk: Bunganya sama setiap tahun.
Pembahasan: Bunga setahun Rp120.000, jadi 5 tahun Rp600.000. Saldonya Rp3.600.000.
:::

:::cek
Uang Rp10.000.000 dengan bunga majemuk 5% per tahun menjadi … setelah 2 tahun.

- [ ] Rp11.000.000
- [ ] Rp10.500.000
- [x] Rp11.025.000
- [ ] Rp12.500.000

Petunjuk: Kalikan 1,05 dua kali.
Pembahasan: $10.000.000 \times 1,1025 = 11.025.000$.
:::

:::cek
Mesin seharga 80 juta rupiah susut 50% per tahun. Nilainya pertama kali di bawah 6 juta setelah …

- [ ] 2 tahun
- [ ] 3 tahun
- [ ] 5 tahun
- [x] 4 tahun

Petunjuk: Tulis nilainya tahun demi tahun.
Pembahasan: 40, 20, 10, lalu 5 juta. Jadi setelah 4 tahun.
:::
