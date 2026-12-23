---
judul: Menghitung, FPB, dan KPK
soal: 1, 2, 4, 5, 6 | 1, 2, 3, 5 | 1, 2, 8, 10
ringkas: Soal hitungan di TKA jarang sulit, tetapi mudah meleset. Kenali tandanya, pilih caranya, lalu periksa yang ditanyakan.
pola: tka
skrip: bilangan
lama: pecahan-desimal-persen, fpb-kpk-pohon-faktor
---
## Peta konsep | Baca tandanya, baru pilih caranya

| Tanda di soal | Yang dipakai |
|---|---|
| Beberapa operasi sekaligus | [Urutan operasi](/Kelas7/Matematika/01 Bilangan Bulat#operasi-hitung-campuran): kurung, pangkat, kali dan bagi, lalu tambah dan kurang |
| Suhu, kedalaman, atau skor yang naik turun | [Bilangan negatif](/Kelas7/Matematika/01 Bilangan Bulat#garis-bilangan-nilai-mutlak): naik ditambah, turun dikurangi |
| Pecahan, desimal, dan persen bercampur | [Samakan bentuknya](/Kelas7/Matematika/02 Bilangan Rasional#konversi-antar-bentuk), biasanya ke desimal |
| "Sebanyak mungkin, tanpa sisa" | [FPB](/Kelas7/Matematika/01 Bilangan Bulat#fpb-dan-kpk): membagi habis |
| "Bersamaan lagi" | [KPK](/Kelas7/Matematika/01 Bilangan Bulat#fpb-dan-kpk): kelipatan yang sama |
| "Sekitar" atau "mendekati" | Bulatkan dulu. Kalau semua faktor dibulatkan ke atas, hasil aslinya pasti lebih kecil |

FPB dan KPK bisa dibaca dari satu gambar yang sama.

:::svg gambar/faktor-bersama.svg
$60 = 2^2 \times 3 \times 5$ dan $84 = 2^2 \times 3 \times 7$. Yang di tengah dikalikan menjadi FPB. Semuanya dikalikan menjadi KPK.
:::

:::rumus Dari faktorisasi prima
- **FPB:** ambil faktor yang dimiliki semua bilangan, dengan pangkat **terkecil**.
- **KPK:** ambil semua faktor yang muncul, dengan pangkat **terbesar**.
:::

## Bedah contoh soal | Kapan bertemu lagi, dan dibagi berapa?

Dua bus berangkat bersama dari terminal, lalu masing-masing punya jadwal sendiri. Atur selangnya dan cari kapan keduanya bertemu lagi.

:::alat bus Dua bus di terminal
Titik berwarna adalah keberangkatan. Garis tegak menandai saat keduanya berangkat bersama.
misi: tiga-enam | Buat kedua bus baru bertemu lagi di menit ke-36, dengan selang yang berbeda
misi: kali | Temukan dua selang berbeda yang KPK-nya **lebih kecil** daripada hasil kalinya
misi: habis | Temukan dua selang berbeda yang KPK-nya sama dengan salah satu selang itu
:::

:::bertahap
### Paket bantuan
Relawan membagi 84 roti dan 60 kotak susu ke dalam paket yang isinya sama, tanpa sisa. Paketnya dibuat sebanyak mungkin. Apa isi setiap paket?
1. "Sebanyak mungkin" dan "tanpa sisa" berarti FPB.
2. $84 = 2^2 \times 3 \times 7$ dan $60 = 2^2 \times 3 \times 5$, jadi FPB-nya $2^2 \times 3 = 12$. Ada 12 paket.
3. Yang ditanya **isinya**, bukan banyak paketnya: $84 : 12 = 7$ roti dan $60 : 12 = 5$ kotak susu.
### Tiga bus sekaligus
Bus A berangkat setiap 12 menit, bus B setiap 18 menit, dan bus C setiap 20 menit. Ketiganya berangkat bersama pukul 06.00. Pukul berapa ketiganya berangkat bersama lagi?
1. "Bersama lagi" berarti KPK. Faktorkan dulu: $12 = 2^2 \times 3$, $18 = 2 \times 3^2$, $20 = 2^2 \times 5$.
2. Pangkat terbesar dari 2 adalah $2^2$, dari 3 adalah $3^2$, dan dari 5 adalah 5. KPK-nya [[180]] menit.
3. Ubah ke jam: 180 menit sama dengan [[3]] jam.
4. Jadi ketiganya berangkat bersama lagi pukul [[09.00|9.00|09:00|9:00|9]].
### Keramik dinding
Dinding dapur berukuran 240 cm kali 180 cm akan ditutup keramik persegi yang sama besar, tanpa ada yang dipotong. Keramiknya dipilih yang sebesar mungkin. Berapa keping yang dibutuhkan?
jawab: 12
satuan: keping
keliru: 60 | Itu panjang sisi keramiknya, FPB dari 240 dan 180. Sekarang hitung berapa keping yang muat.
keliru: 720 | Itu KPK. Keramik harus **membagi habis** kedua sisi dinding, jadi pakai FPB.
keliru: 7 | Kamu menjumlahkan. Banyak keping adalah baris dikali kolom.
bahas: FPB dari 240 dan 180 adalah 60, jadi sisi keramiknya 60 cm. Muat $240 : 60 = 4$ kolom dan $180 : 60 = 3$ baris, yaitu $4 \times 3 = 12$ keping.
:::

:::contoh Pecahan campuran
Berapa hasil dari $3\frac14 + 1\frac56 - \frac23$?
1. Ubah ke pecahan biasa: $\frac{13}{4} + \frac{11}{6} - \frac23$.
2. Samakan penyebutnya menjadi 12: $\frac{39}{12} + \frac{22}{12} - \frac{8}{12} = \frac{53}{12}$.
3. Kembalikan ke pecahan campuran: 53 dibagi 12 adalah 4, sisanya 5.
Jawaban: $4\frac{5}{12}$
:::

:::contoh Mengurutkan bentuk yang berbeda
Urutkan dari yang terkecil: $\frac78$; 0,86; 88%; dan $\frac56$.
1. Ubah semuanya ke desimal: $\frac78 = 0,875$; $88\% = 0,88$; $\frac56 \approx 0,833$.
2. Bandingkan dari angka di belakang koma yang pertama, lalu yang kedua.
3. Tulis jawabannya dalam bentuk semula.
Jawaban: $\frac56$; 0,86; $\frac78$; 88%
:::

## Jebakan umum | Hitungannya benar, jawabannya salah

:::jebakan
### Kali dan bagi sama kuat
salah: $24 : 4 \times 2 = 3$
benar: $24 : 4 \times 2 = 12$
Perkalian tidak didahulukan dari pembagian. Kerjakan dari kiri: $24 : 4 = 6$, lalu $6 \times 2 = 12$. Tambah dan kurang juga begitu.
### Mengurangi bilangan negatif
salah: $-5 - (-8) = -13$
benar: $-5 - (-8) = 3$
Mengurangi berarti menambah lawannya: $-5 + 8 = 3$.
### Berhenti di KPK
salah: KPK selalu jawaban akhirnya
benar: KPK adalah waktu atau jumlah, lalu baca lagi yang ditanya
Roda bergigi 20 bertaut dengan roda bergigi 30. KPK-nya 60, artinya 60 gigi sudah lewat. Roda kecil berputar $60 : 20 = 3$ kali.
:::

## Latihan berwaktu | Tiga soal, 7,5 menit

Di TKA tersedia 75 menit untuk 30 soal ([ketentuan 2026](https://bbpmpjatim.kemendikdasmen.go.id/main/ini-jadwal-lengkap-tka-sd-dan-smp-2026-dan-sesinya/)), rata-rata 2,5 menit per soal. Pasang pengatur waktu di ponselmu, lalu mulai.

:::cek
Dalam sebuah permainan, jawaban benar bernilai 5, jawaban salah bernilai $-3$, dan soal kosong bernilai $-1$. Dari 30 soal, Bima menjawab 24 soal dan 19 di antaranya benar. Berapa skornya?
- [ ] 80
- [x] 74
- [ ] 86
- [ ] 95
Petunjuk: Hitung dulu berapa yang salah dan berapa yang kosong.
Pembahasan: Yang salah $24 - 19 = 5$ dan yang kosong $30 - 24 = 6$. Skornya $19 \times 5 + 5 \times (-3) + 6 \times (-1) = 95 - 15 - 6 = 74$.
:::

:::cek
Harga kain Rp24.750 per meter. Tanpa menghitung persis, apa yang pasti benar tentang harga 19,6 meter kain itu?
- [x] Sedikit kurang dari Rp500.000
- [ ] Sedikit lebih dari Rp500.000
- [ ] Tepat Rp500.000
- [ ] Lebih dekat ke Rp400.000
Petunjuk: Bulatkan kedua angkanya. Dibulatkan ke atas atau ke bawah?
Pembahasan: $20 \times 25.000 = 500.000$. Kedua angka dibulatkan ke atas, jadi harga aslinya pasti lebih kecil, tetapi masih dekat.
:::

:::cek
Rani menyiram anggrek setiap 6 hari dan memberinya pupuk setiap 8 hari. Pada 10 April ia melakukan keduanya. Tanggal berapa ia melakukan keduanya lagi untuk pertama kali?
- [ ] 24 April
- [ ] 28 Mei
- [ ] 3 Mei
- [x] 4 Mei
Petunjuk: Cari KPK-nya, lalu ingat April hanya sampai tanggal 30.
Pembahasan: KPK dari 6 dan 8 adalah 24. Dari 10 April ke 30 April ada 20 hari, sisanya 4 hari, jadi jatuh pada 4 Mei.
:::
