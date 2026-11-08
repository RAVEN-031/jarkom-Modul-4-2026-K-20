# 🎤 SCRIPT DEMO PRAKTIKUM MODUL 4 - KELOMPOK K-20
### Panduan & Naskah Presentasi di Hadapan Asisten Lab
**Topik:** Perhitungan CIDR, Pohon Penggabungan, dan Subnetting Alokasi IP  
**Kelompok:** K-20  
**Prefix Ditugaskan:** `192.221.0.0/19`

---

## 📌 DAFTAR ISI NASKAH DEMO
1. [Bagian 0: Pembukaan & Gambaran Umum Jaringan](#bagian-0-pembukaan--gambaran-umum-jaringan)
2. [Bagian 1: Cara Menghitung Kebutuhan IP & Menentukan Prefix (A1 - A25)](#bagian-1-cara-menghitung-kebutuhan-ip--menentukan-prefix-a1---a25)
3. [Bagian 2: Cara Perhitungan CIDR (Pohon Penggabungan / Bottom-Up)](#bagian-2-cara-perhitungan-cidr-pohon-penggabungan--bottom-up)
4. [Bagian 3: Cara Subnetting & Alokasi Alamat IP (Top-Down)](#bagian-3-cara-subnetting--alokasi-alamat-ip-top-down)
5. [Bagian 4: Penjelasan Efisiensi Routing & Supernetting di GNS3](#bagian-4-penjelasan-efisiensi-routing--supernetting-di-gns3)
6. [Bagian 5: Skenario Live Demo & Pengujian Ping](#bagian-5-skenario-live-demo--pengujian-ping)
7. [Bagian 6: Cheat Sheet Tanya-Jawab (Antisipasi Pertanyaan Asisten)](#bagian-6-cheat-sheet-tanya-jawab-antisipasi-pertanyaan-asisten)

---

## Bagian 0: Pembukaan & Gambaran Umum Jaringan
> **Ucapan ke Asisten:**
> *"Selamat pagi/siang Kak [Nama Asisten]. Kami dari Kelompok K-20 ingin mendemokan hasil pengerjaan Praktikum Modul 4 Komunikasi Data dan Jaringan Komputer.*
> 
> *Pada modul ini, kelompok kami mendapatkan alokasi prefix IP **`192.221.0.0/19`** dengan total kapasitas **8.192 alamat IP** (dari `192.221.0.0` sampai `192.221.31.255`).*
> 
> *Topologi jaringan 'The Wired' kami terdiri dari **13 Router**, **25 Subnet (A1 s.d. A25)**, dan **25 Host riil**, dengan total akumulasi host riil dan router sebanyak **2.814 host**.*
> 
> *Sesuai ketentuan modul, simulator **GNS3** dikonfigurasi menggunakan metode **CIDR (Pohon Penggabungan)**, sedangkan simulator **Cisco Packet Tracer** menggunakan metode **VLSM**."*

---

## Bagian 1: Cara Menghitung Kebutuhan IP & Menentukan Prefix (A1 - A25)
> **Ucapan ke Asisten:**
> *"Sebelum melakukan penggabungan CIDR, langkah pertama yang kami lakukan adalah menghitung kebutuhan IP di setiap subnet A1 sampai A25 sesuai **Aturan Modul 4 Poin 8**.*
> 
> *Rumus yang kami gunakan adalah:*
> 1. $\text{Kebutuhan Subnet} = \text{Jumlah Host Riil} + \text{Jumlah Interface Router pada Subnet Tersebut}$
> 2. $\text{Total IP yang Harus Ditampung} = \text{Kebutuhan Subnet} + 2 \text{ (1 untuk Network ID dan 1 untuk Broadcast ID)}$
> 3. *Kemudian dicari kelipatan pangkat 2 terkecil ($2^n$) yang memenuhi: $2^n \ge \text{Total IP}$*
> 4. *Maka panjang Prefix CIDR-nya adalah: $\text{Prefix} = 32 - n$*
> 
> *Sebagai contoh konkret:*
> * **Contoh Subnet Besar (Subnet A6)**:  
>   *Jalur Psyche ke Karl dan Lin. Host Karl (400) + Lin (480) + 1 interface router Psyche = 881 host.  
>   Ditambah 2 (Net ID & Broadcast) = **883 IP**.  
>   Pangkat 2 terkecil yang muat adalah $2^{10} = 1.024 \text{ IP}$.  
>   Maka prefix-nya adalah $32 - 10 = \mathbf{/22}$ dengan netmask `255.255.252.0`.*
> 
> * **Contoh Subnet Sedang (Subnet A1)**:  
>   *Jalur Cyberia ke JJ dan MyuMyu. Host JJ (60) + MyuMyu (65) + 1 router Cyberia = 126 host.  
>   Ditambah 2 = **128 IP**.  
>   Pangkat 2 terkecil adalah $2^7 = 128 \text{ IP}$.  
>   Maka prefix-nya adalah $32 - 7 = \mathbf{/25}$ dengan netmask `255.255.255.128`.*
> 
> * **Contoh Subnet Router-ke-Router (Subnet A2)**:  
>   *Jalur Point-to-Point antara router Cyberia dan router Wired. Hanya ada 2 interface router.  
>   Ditambah 2 = **4 IP**.  
>   Pangkat 2 terkecil adalah $2^2 = 4 \text{ IP}$.  
>   Maka prefix-nya adalah $32 - 2 = \mathbf{/30}$ dengan netmask `255.255.255.252`.*
> 
> *Dengan cara ini, seluruh 25 subnet dari A1 hingga A25 berhasil kami tentukan prefix-nya tanpa ada kekurangan IP sama sekali."*

---

## Bagian 2: Cara Perhitungan CIDR (Pohon Penggabungan / Bottom-Up)
> **Ucapan ke Asisten:**
> *"Selanjutnya untuk metode CIDR di GNS3, kami menyusun **Pohon Penggabungan CIDR** secara **Bottom-Up** (dari daun ke akar).*
> 
> *Perbedaan mendasar CIDR dengan VLSM adalah: jika VLSM hanya mengurutkan subnet dari terbesar ke terkecil tanpa memperhatikan topologi, maka **CIDR menggabungkan subnet yang berada pada cabang topologi yang sama** agar nanti saat routing, kita bisa melakukan **Route Aggregation (Supernetting)**.*
> 
> *Logika penggabungan kami lakukan dalam 5 tahap:*
> 
> 1. **Tahap I (Subnet Daun $\rightarrow$ Blok B1 s.d. B13)**:
>    * Subnet yang saling bertetangga dijumlahkan kapasitasnya, lalu dicari blok $2^n$ terdekat yang menampungnya.
>    * *Contoh B1*: Menggabungkan `A6 (/22)` dan `A11 (/22)`.  
>      $\text{Total} = 1024 + 1024 = 2048 \text{ IP} \rightarrow 2^{11} \rightarrow \mathbf{/21}$.
>    * *Contoh B2*: Menggabungkan `A8 (/23)` dan `A7 (/26)`.  
>      $\text{Total} = 512 + 64 = 576 \text{ IP} \rightarrow \text{dibulatkan ke } 1024 \text{ IP} (2^{10}) \rightarrow \mathbf{/22}$.
>    * *Contoh B5*: Menggabungkan `A12 (/24)` dan `A14 (/24)` pada router Navi.  
>      $\text{Total} = 256 + 256 = 512 \text{ IP} \rightarrow \mathbf{/23}$.
>    * *Contoh B13*: Menggabungkan `A1 (/25)` dan `A2 (/30)` di Cyberia.  
>      $\text{Total} = 128 + 4 = 132 \text{ IP} \rightarrow \text{dibulatkan ke } 256 \text{ IP} (2^8) \rightarrow \mathbf{/24}$.
> 
> 2. **Tahap II (Blok B $\rightarrow$ Blok C1 s.d. C5)**:
>    * `C1` menggabungkan `B1 (/21)` + `B2 (/22)` $= 2048 + 1024 = 3072 \text{ IP} \rightarrow \text{muat di } 4096 \text{ IP} \rightarrow \mathbf{/20}$.
>    * `C2` menggabungkan subnet Navi `B5 (/23)` + `B6 (/25)` $\rightarrow \mathbf{/22}$.
>    * `C3` menggabungkan sayap Tachibana `B7 (/22)` + `B8 (/25)` $\rightarrow \mathbf{/21}$.
> 
> 3. **Tahap III (Blok C $\rightarrow$ Blok D1 s.d. D3)**:
>    * `D1` menampung seluruh sayap kiri (C1) $\rightarrow \mathbf{/20}$.
>    * `D2` menampung rantai dalam Tachibana s.d. Shibuya (C3 + C4) $\rightarrow \mathbf{/20}$.
>    * `D3` menampung Navi dan Cyberia (C2 + C5) $\rightarrow \mathbf{/21}$.
> 
> 4. **Tahap IV (Blok D $\rightarrow$ Blok E1 & E2)**:
>    * `E1` (Cabang Kiri) = D1 $\rightarrow \mathbf{/20}$ (Kapasitas 4.096 IP).
>    * `E2` (Cabang Kanan) = D2 + D3 $\rightarrow \mathbf{/20}$ (Kapasitas 4.096 IP).
> 
> 5. **Tahap V (Root Akhir / F1)**:
>    * Menggabungkan `E1 (/20)` + `E2 (/20)` $= 4096 + 4096 = 8192 \text{ IP}$.
>    * Menghasilkan akar utama **`F1` dengan prefix `/19`**, tepat sama dengan IP Prefix kelompok kami yaitu **`192.221.0.0/19`**."*

---

## Bagian 3: Cara Subnetting & Alokasi Alamat IP (Top-Down)
> **Ucapan ke Asisten:**
> *"Setelah pohon penggabungan bottom-up selesai dan terbukti muat di `/19`, kami melakukan proses alokasi alamat IP secara **Top-Down** (dari akar ke daun).*
> 
> *Akar `192.221.0.0/19` kami pecah menjadi dua blok `/20`:*
> 1. **Blok Kiri (`E1`): `192.221.0.0/20`** (Rentang `192.221.0.0` sampai `192.221.15.255`):
>    * Blok ini khusus dialokasikan untuk seluruh subnet di **Sayap Kiri (Wired ke Psyche, Copland, Schumann, dan Accela)**:
>      * `A6` (Psyche): `192.221.0.0/22` (Broadcast: `192.221.3.255`, IP Usable: `.0.1` s.d. `.3.254`).
>      * `A11` (Accela): `192.221.4.0/22` (Broadcast: `192.221.7.255`, IP Usable: `.4.1` s.d. `.7.254`).
>      * `A8` (Copland): `192.221.8.0/23` (Broadcast: `192.221.9.255`, IP Usable: `.8.1` s.d. `.9.254`).
>      * `A7` (Copland): `192.221.10.0/26` (Broadcast: `192.221.10.63`).
>      * `A3` (Switch2): `192.221.10.64/29`.
>      * `A9` (Akashic): `192.221.10.72/29`.
>      * `A10` (Accela Link): `192.221.10.80/30`.
> 
> 2. **Blok Kanan (`E2`): `192.221.16.0/20`** (Rentang `192.221.16.0` sampai `192.221.31.255`):
>    * Blok ini dialokasikan untuk **Sayap Tengah (Navi)**, **Sayap Kanan (Tachibana s.d. Shibuya)**, dan **Cyberia**:
>      * Subnet Navi: `A12` (`192.221.16.0/24`), `A14` (`192.221.17.0/24`), `A13` (`192.221.18.0/26`), `A4` (`192.221.18.64/30`).
>      * Subnet Rantai Kanan: `A15` (`192.221.20.0/23`), `A17` (`192.221.22.0/25`), `A19` (`192.221.22.128/26`), `A25` (`192.221.22.192/26`).
>      * Subnet Penghubung: `A23` (`192.221.23.0/27`), `A21` (`192.221.23.32/29`), dan point-to-point `/30` (`A5`, `A16`, `A18`, `A20`, `A22`, `A24`) di rentang `192.221.23.40` s.d. `192.221.23.63`.
>      * Subnet Cyberia: `A1` (`192.221.24.0/25`) dan `A2` (`192.221.24.128/30`).
> 
> *Keuntungan alokasi berstruktur ini adalah **100% tidak ada IP yang overlap**, dan setiap router memegang blok yang kontinu."*

---

## Bagian 4: Penjelasan Efisiensi Routing & Supernetting di GNS3
> **Ucapan ke Asisten:**
> *"Kak, salah satu penilaian penting di modul ini adalah **Efisiensi Routing (Poin 4d & 4e)**. Di sini kami memanfaatkan keunggulan terbesar metode CIDR, yaitu **Route Aggregation / Supernetting**.*
> 
> *Sebagai bukti efisiensi:*
> * **Di Router Cyberia**:  
>   *Cyberia berada di paling atas dekat NAT. Di belakang router Wired terdapat 23 subnet berbeda. Jika tidak pakai CIDR, kita harus menulis 23 baris static route di Cyberia.*  
>   *Namun karena pohon CIDR kami membagi jaringan menjadi 2 blok `/20`, di Cyberia kami cukup menuliskan **hanya 2 baris rute supernetting**:*
>   ```bash
>   ip route add 192.221.0.0/20 via 192.221.24.130
>   ip route add 192.221.16.0/20 via 192.221.24.130
>   ```
>   *Hanya dengan 2 baris ini, Cyberia sudah bisa meneruskan paket ke seluruh 23 subnet di bawah Wired secara akurat.*
> 
> * **Di Router Wired**:  
>   *Wired bertindak sebagai distributor utama. Untuk mengarahkan paket ke sayap kanan terdalam (dari Deus hingga Shibuya), Wired tidak perlu mencatat subnet Deus, Knights, Phantoma, Shibuya satu per satu. Cukup merangkumnya ke arah Tachibana:*
>   ```bash
>   ip route add 192.221.20.0/22 via 192.221.23.42
>   ip route add 192.221.22.0/23 via 192.221.23.42
>   ```
> 
> * **Di Node/Host**:  
>   *Setiap host cukup memiliki **1 baris default gateway** yang mengarah ke interface router lokalnya.*
> 
> * **Akses Internet (NAT)**:  
>   *Di router Cyberia, kami mengaktifkan NAT Masquerade pada interface `eth0`:*
>   ```bash
>   iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
>   ```
>   *Sehingga seluruh host dari sayap terdalam (seperti host Lain dan Mika) bisa mengakses internet secara transparan."*

---

## Bagian 5: Skenario Live Demo & Pengujian Ping
> **Ucapan ke Asisten:**
> *"Sekarang kami akan menunjukkan pembuktian live konektivitas di GNS3.*
> 
> *Kami akan menguji konektivitas dari titik terjauh yaitu host **`lain`** (di Subnet A25 / Shibuya) melintasi 7 lompatan router:*
> 
> 1. **Uji Ping ke Gateway Lokal (Shibuya)**:
>    ```bash
>    # Di console host 'lain':
>    ping -c 2 192.221.22.193
>    # Hasil: 0% packet loss
>    ```
> 
> 2. **Uji Ping Antar-Sayap (Dari 'lain' di ujung kanan ke 'kari' di Subnet A6 Sayap Kiri)**:
>    ```bash
>    ping -c 2 192.221.0.2
>    # Hasil: 0% packet loss (Membuktikan routing sayap kanan -> wired -> sayap kiri sukses)
>    ```
> 
> 3. **Uji Ping ke Sayap Tengah (Dari 'lain' ke 'alice' di Subnet A12 Navi)**:
>    ```bash
>    ping -c 2 192.221.16.2
>    # Hasil: 0% packet loss
>    ```
> 
> 4. **Uji Ping ke Gateway Sentral (Dari 'lain' ke 'jj' di Subnet A1 Cyberia)**:
>    ```bash
>    ping -c 2 192.221.24.3
>    # Hasil: 0% packet loss
>    ```
> 
> 5. **Uji Akses Internet (Dari 'lain' ke DNS Google melalui NAT Cyberia)**:
>    ```bash
>    ping -c 2 8.8.8.8
>    # Hasil: 0% packet loss (Membuktikan paket keluar ke NAT1 dan kembali dengan sukses)
>    ```
> 
> *Semua node telah kami tanamkan konfigurasi permanen di `/etc/network/interfaces` dan skrip `/root/setup.sh` sesuai aturan modul, sehingga saat container di-restart, jaringan langsung otomatis berjalan."*

---

## Bagian 6: Cheat Sheet Tanya-Jawab (Antisipasi Pertanyaan Asisten)

### Q1: "Apa perbedaan mendasar metode CIDR (di GNS3) dengan VLSM (di Packet Tracer)?"
> **Jawaban:**  
> *"Perbedaan utamanya terletak pada **struktur penggabungan dan perutean**.  
> Pada **VLSM**, alokasi IP dilakukan murni dengan mengurutkan subnet dari kebutuhan host terbesar ke terkecil secara linier tanpa memperhatikan topologi.  
> Sedangkan pada **CIDR**, kita membangun **Pohon Penggabungan Hierarkis (Bottom-Up)** yang mengelompokkan subnet berdasarkan cabang topologinya. Tujuannya adalah agar router di level atas dapat melakukan **Route Aggregation / Supernetting** (meringkas banyak rute menjadi satu atau dua baris rute saja). Jika memakai VLSM, rute tidak bisa diringkas karena IP-nya terpencar di berbagai sayap."*

### Q2: "Kenapa di rumus penentuan IP harus ditambah 2 (+2)?"
> **Jawaban:**  
> *"Karena dalam setiap blok subnet IPv4, alamat pertama selalu dialokasikan sebagai **Network ID** (pengenal jaringan) dan alamat terakhir dialokasikan sebagai **Broadcast Address** (alamat untuk broadcast ke seluruh host di subnet). Keduanya tidak boleh dipasang pada perangkat host/router, sehingga kapasitas riil yang harus disediakan adalah $\text{Kebutuhan Host} + 2$."*

### Q3: "Mengapa di router Cyberia rute baliknya cukup 2 baris saja?"
> **Jawaban:**  
> *"Karena seluruh 23 subnet di bawah router Wired sudah kami kelompokkan secara hierarkis ke dalam dua blok supernet `/20`, yaitu `192.221.0.0/20` untuk sayap kiri dan `192.221.16.0/20` untuk sayap tengah serta kanan. Cukup dengan mengarahkan kedua blok `/20` ini ke IP `192.221.24.130` (interface Wired), router Cyberia sudah tahu ke mana harus melempar paket tanpa membebani tabel routing dengan puluhan baris."*

### Q4: "Kenapa kalian menggunakan Static Routing dan bukan Dynamic Routing (OSPF/RIP)?"
> **Jawaban:**  
> *"Sesuai dengan esensi praktikum Modul 4 yang menguji pemahaman mendalam tentang **Classless Addressing, CIDR Tree, dan Route Aggregation**. Dengan Static Routing berbasis CIDR, kita membuktikan pemahaman presisi jalur forwarding paket dari hop ke hop tanpa beban protokol routing dinamis."*

### Q5: "Di mana kalian menyimpan script konfigurasi di setiap node GNS3?"
> **Jawaban:**  
> *"Sesuai aturan Modul 4 Poin 5, skrip disimpan di **/root/setup.sh** pada setiap node. Selain itu, kami juga menanamkannya langsung di berkas **/etc/network/interfaces** sistem Linux container Alpine/Debian agar konfigurasi bersifat permanen dan otomatis aktif saat container dinyalakan."*

---

> [!TIP]
> **Petunjuk Tambahan Saat Demo**:
> Anda juga memiliki program CLI interaktif di laptop Anda:
> Jalankan perintah berikut di PowerShell / Terminal untuk menampilkan kalkulator dan rincian subnet secara instan jika asisten memintanya:
> ```powershell
> python demo_cidr.py rumus     # Tampilkan tabel perhitungan rumus A1-A25
> python demo_cidr.py tree      # Tampilkan rincian pohon penggabungan Tahap I-V
> python demo_cidr.py alokasi   # Tampilkan tabel subnetting CIDR lengkap
> python demo_cidr.py A6        # Cek cepat rincian subnet A6
> ```
