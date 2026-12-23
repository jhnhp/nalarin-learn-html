---
judul: Sudut Pusat dan Sudut Keliling
soal: 1, 8 | 1 | 1, 18
ringkas: Semua kursi di satu lingkaran melihat panggung dengan sudut yang sama, yaitu setengah dari sudut di pusatnya.
pola: matematika
sampul: gambar/teater.webp
skrip: lingkaran
---

## Teka-teki | Kursi dengan pandangan terlebar

![Teater terbuka dari belakang penonton. Kursi kuning di baris depan melengkung dari satu ujung panggung ke ujung lainnya](gambar/teater.webp)

Kursi kuning di baris depan terletak pada satu lingkaran. Lingkaran itu juga melewati kedua ujung panggung.

:::tebak kursi
Dari kursi kuning mana sudut pandang ke panggung paling lebar?
- Kursi tepat di tengah
- Kursi yang paling dekat dengan ujung panggung
- * Semuanya sama lebar
terbukti: Kursinya boleh pindah, sudut pandangnya tetap.
meleset: Sudut pandangnya sama di semua kursi kuning. Buktikan dengan memindahkan kursinya.
:::

## Cari polanya | Pindahkan kursi, lalu lebarkan panggung

:::alat panggung Sudut dari kursi dan dari pusat
Geser kursinya dulu. Setelah itu, ubah lebar panggungnya.
misi: tiga | Lihat panggung yang sama dari kiri, tengah, dan kanan
misi: tigalima | Buat sudut di kursi 35°
misi: siku | Buat sudut di kursi tepat 90°
:::

Sudut di kursi tidak berubah saat kursinya pindah. Besarnya selalu setengah dari sudut di pusat.

## Kenapa begitu | Dua segitiga sama kaki

:::svg gambar/bukti-sudut.svg
$OA$, $OB$, dan $OC$ sama panjang karena ketiganya jari-jari.
:::

Segitiga $AOC$ sama kaki. Kedua sudut alasnya $a$, jadi sudut luarnya di $O$ adalah $2a$. Di sebelahnya, sudutnya $b$ dan $2b$.

$$\angle AOB = 2a + 2b = 2 \times \angle ACB$$

Kalau $O$ di luar sudutnya, kedua bagian itu dikurangkan. Hasilnya tetap dua kali.

## Rumus dan syaratnya | Dua kali lipat

:::rumus Sudut pusat dan sudut keliling
$$\angle AOB = 2 \times \angle ACB$$

**Sudut pusat** berujung di $O$, dan **sudut keliling** berujung di tepi lingkaran. Keduanya harus menghadap busur yang sama.
:::

Akibatnya, semua sudut keliling yang menghadap busur yang sama sama besar. Besar busur diukur dengan sudut pusatnya, jadi busur yang lebih dari setengah lingkaran membuat sudut keliling tumpul.

:::svg gambar/tiga-letak.svg
Sudut keliling selalu setengah dari busur ungu yang dihadapnya.
:::

## Contoh bertahap | Cari busur yang dihadap

:::bertahap
### Dari keliling ke pusat
Titik $A$, $B$, dan $C$ terletak pada lingkaran berpusat $O$. Kalau $\angle ACB = 42^\circ$ dan $C$ di busur besar $AB$, berapa $\angle AOB$?
1. Kedua sudut menghadap busur kecil $AB$.
2. Sudut pusatnya dua kali sudut kelilingnya.
3. $\angle AOB = 2 \times 42^\circ = 84^\circ$
### Menghadap busur besar
Titik $C$ di busur kecil $AB$ dan $\angle AOB = 130^\circ$. Berapa $\angle ACB$?
1. Yang dihadap $C$ adalah busur besar $AB$. Besarnya $360^\circ - 130^\circ =$ [[230|230°]] derajat.
2. $\angle ACB = \frac12 \times 230^\circ =$ [[115|115°]] derajat.
### Dua sudut keliling
Sudut keliling $PRQ$ dan $PSQ$ menghadap busur $PQ$ yang sama. Sudut pusatnya $\angle POQ = 96^\circ$. Berapa derajat $\angle PRQ + \angle PSQ$?
jawab: 96
satuan: derajat
keliru: 48 | Itu satu sudut keliling. Yang ditanyakan jumlah keduanya.
keliru: 192 | Sudut keliling setengah dari sudut pusat, bukan sama besar.
bahas: Masing-masing $\frac12 \times 96^\circ = 48^\circ$, jadi jumlahnya $96^\circ$.
:::

## Jebakan umum | Busur mana yang dihadap

:::jebakan
### Terbalik mengalikan dan membagi
salah: $\angle AOB = 84^\circ$, jadi $\angle ACB = 168^\circ$
benar: $\angle ACB = 84^\circ : 2 = 42^\circ$
Dari tepi, busurnya lebih jauh daripada dari pusat. Sudutnya pasti lebih sempit.
### Selalu memakai busur kecil
salah: $C$ di busur kecil dan $\angle AOB = 130^\circ$, jadi $\angle ACB = 65^\circ$
benar: $\angle ACB = \frac12 \times 230^\circ = 115^\circ$
Lihat ke seberang titik sudutnya. Busur di seberang itulah yang dihadap.
:::

## Cek | Uji pemahamanmu

:::cek
Titik $C$ terletak di busur besar $AB$ pada lingkaran berpusat $O$. Kalau $\angle AOB = 78^\circ$, besar $\angle ACB$ adalah …

- [ ] $156^\circ$
- [x] $39^\circ$
- [ ] $78^\circ$
- [ ] $102^\circ$

Petunjuk: Mana yang berujung di pusat, dan mana yang berujung di tepi?
Pembahasan: Sudut kelilingnya setengah dari $78^\circ$, yaitu $39^\circ$. Jawaban $156^\circ$ terbalik, karena mengalikan dua.
:::

:::cek
Titik $K$, $L$, $M$, dan $N$ terletak pada satu lingkaran. Sudut $KML$ dan $KNL$ menghadap busur $KL$ yang sama. Kalau $\angle KML = (2x + 10)^\circ$ dan $\angle KNL = 50^\circ$, nilai $x$ adalah …

- [ ] 45
- [ ] 25
- [ ] 7,5
- [x] 20

Petunjuk: Kedua sudutnya sudut keliling pada busur yang sama.
Pembahasan: Keduanya sama besar, jadi $2x + 10 = 50$ dan $x = 20$. Nilai 45 muncul kalau salah satunya dikira sudut pusat.
:::

:::cek
Titik $C$ terletak di busur kecil $AB$. Kalau $\angle AOB = 140^\circ$, besar $\angle ACB$ adalah …

- [x] $110^\circ$
- [ ] $70^\circ$
- [ ] $140^\circ$
- [ ] $220^\circ$

Petunjuk: Busur yang dihadap $C$ ada di seberangnya.
Pembahasan: Busur besarnya $360^\circ - 140^\circ = 220^\circ$, jadi sudutnya $110^\circ$. Sudut $70^\circ$ milik titik di busur besar.
:::
