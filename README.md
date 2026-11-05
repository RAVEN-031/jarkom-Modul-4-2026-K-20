# Laporan Resmi Praktikum Modul 4 Komunikasi Data & Jaringan Komputer 2026
### Serial Experiments Lain Layer:04 – The Wired Expansion

**Kelompok K-20 | IP Prefix: `192.221.0.0/19`**

---

## 📌 Daftar Isi
1. [Gambaran Umum & Ketentuan Modul](#1-gambaran-umum--ketentuan-modul)
2. [Langkah Perhitungan Subnetting (Tabel Rute A1 - A25)](#2-langkah-perhitungan-subnetting-tabel-rute-a1---a25)
   - [2.1 Rumus Kebutuhan IP Riil (+ Router & +2)](#21-rumus-kebutuhan-ip-riil--router---2)
   - [2.2 Tabel Rute Subnet A1 s.d. A25](#22-tabel-rute-subnet-a1-sd-a25)
3. [Perhitungan Metode CIDR (GNS3)](#3-perhitungan-metode-cidr-gns3)
   - [3.1 Cara Menghitung Pohon Penggabungan (Bottom-Up)](#31-cara-menghitung-pohon-penggabungan-bottom-up)
   - [3.2 Tabel Hasil Penggabungan CIDR (Tahap I s.d. V)](#32-tabel-hasil-penggabungan-cidr-tahap-i-sd-v)
   - [3.3 Cara Membagi Alamat IP CIDR (Top-Down)](#33-cara-membagi-alamat-ip-cidr-top-down)
   - [3.4 Tabel Lengkap Pembagian IP CIDR](#34-tabel-lengkap-pembagian-ip-cidr)
4. [Perhitungan Metode VLSM (Cisco Packet Tracer)](#4-perhitungan-metode-vlsm-cisco-packet-tracer)
   - [4.1 Cara Menghitung Alokasi VLSM (Host Terbesar ke Terkecil)](#41-cara-menghitung-alokasi-vlsm-host-terbesar-ke-terkecil)
   - [4.2 Tabel Lengkap Pembagian IP VLSM](#42-tabel-lengkap-pembagian-ip-vlsm)
5. [Panduan Langkah Demi Langkah Cara Konfigurasi di GNS3](#5-panduan-langkah-demi-langkah-cara-konfigurasi-di-gns3)
   - [5.1 Di Mana & Bagaimana Memasukkan Konfigurasi](#51-di-mana--bagaimana-memasukkan-konfigurasi)
   - [5.2 Pengaturan Jumlah Adapter Router di GNS3](#52-pengaturan-jumlah-adapter-router-di-gns3)
   - [5.3 Script Konfigurasi Lengkap Seluruh 13 Router](#53-script-konfigurasi-lengkap-seluruh-13-router)
   - [5.4 Script Konfigurasi Lengkap Seluruh 25 Host](#54-script-konfigurasi-lengkap-seluruh-25-host)
6. [Pengujian Konektivitas & Panduan Demo Asisten](#6-pengujian-konektivitas--panduan-demo-asisten)
   - [6.1 Skenario Pengujian Ping Antar-Node](#61-skenario-pengujian-ping-antar-node)
   - [6.2 Uji Akses Internet (NAT Masquerade)](#62-uji-akses-internet-nat-masquerade)
   - [6.3 FAQ & Panduan Menjawab Pertanyaan Asisten](#63-faq--panduan-menjawab-pertanyaan-asisten)

---

## 1. Gambaran Umum & Ketentuan Modul

Praktikum Modul 4 menuntut implementasi pengalamatan IP jaringan skala besar *The Wired* menggunakan dua simulator berbeda dengan dua metode *classless* berbeda:
* **GNS3**: Menggunakan metode **CIDR (Pohon Penggabungan & Subnetting Hierarkis)**.
* **Cisco Packet Tracer (CPT)**: Menggunakan metode **VLSM (Variable Length Subnet Mask)**.
* **IP Prefix Kelompok K-20**: **`192.221.0.0/19`** (Mencakup rentang `192.221.0.0` sampai `192.221.31.255`, total 8.192 alamat IP).

### Arsitektur Jaringan:
* **Gateway Sentral**: Router **`Cyberia`** terhubung langsung ke node **NAT / Internet** pada antarmuka `eth0`.
* **Hub Utama**: Router **`Wired`** menghubungkan `Cyberia` ke 3 sayap jaringan:
  1. **Sayap Kiri (Switch2)**: Menghubungkan router `Psyche`, `Copland`, dan `Schumann` (serta diteruskan ke `Accela`).
  2. **Sayap Tengah**: Menghubungkan router `Navi` ke 3 subnet switch (`Switch6`, `Switch7`, `Switch8`).
  3. **Sayap Kanan Terdalam**: Rantai linier berjenjang:  
     `Tachibana` $\rightarrow$ `Deus` $\rightarrow$ `Protocol7` $\rightarrow$ `Knights` $\rightarrow$ `Phantoma` $\rightarrow$ `Shibuya` (tempat host `Lain` dan `Mika`).

---

## 2. Langkah Perhitungan Subnetting (Tabel Rute A1 - A25)

### 2.1 Rumus Kebutuhan IP Riil (+ Router & +2)
Sesuai Peraturan Praktikum Modul 4 Poin 8:
$$\text{Kebutuhan Subnet} = \text{Jumlah Host Riil} + \text{Jumlah Interface Router pada Subnet Tersebut}$$

Untuk menentukan ukuran blok dan prefix:
$$\text{Total IP yang Harus Ditampung} = \text{Kebutuhan Subnet} + 2 \text{ (untuk Network ID dan Broadcast)}$$

Cari pangkat 2 terkecil ($2^n$) yang memenuhi:
$$2^n \ge \text{Total IP yang Harus Ditampung}$$
$$\text{Prefix (CIDR)} = 32 - n$$
$$\text{Subnet Mask (Oktet Terakhir)} = 256 - 2^n$$

---

### 2.2 Tabel Rute Subnet A1 s.d. A25

| Subnet | Jalur Rute Topologi | Host Riil + Router | Total IP (+2) | Pangkat Terdekat ($2^n$) | Prefix Terpilih | Netmask Desimal |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **A1** | Cyberia > JJ, MyuMyu | 126 | 128 | $2^7 = 128$ | **/25** | `255.255.255.128` |
| **A2** | Cyberia > Wired | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A3** | Wired > Switch2 > Psyche, Copland, Schumann | 4 | 6 | $2^3 = 8$ | **/29** | `255.255.255.248` |
| **A4** | Wired > Navi | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A5** | Wired > Tachibana | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A6** | Psyche > Switch3 > Karl, Lin | 881 | 883 | $2^{10} = 1024$| **/22** | `255.255.252.0` |
| **A7** | Copland > Juri | 32 | 34 | $2^6 = 64$ | **/26** | `255.255.255.192` |
| **A8** | Copland > Switch4 > Masayuki | 301 | 303 | $2^9 = 512$ | **/23** | `255.255.254.0` |
| **A9** | Schumann > Akashic | 4 | 6 | $2^3 = 8$ | **/29** | `255.255.255.248` |
| **A10** | Schumann > Accela | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A11** | Accela > Switch5 > Omnipresence, Denpa | 514 | 516 | $2^{10} = 1024$| **/22** | `255.255.252.0` |
| **A12** | Navi > Switch6 > Alice, Reika | 254 | 256 | $2^8 = 256$ | **/24** | `255.255.255.0` |
| **A13** | Navi > Switch7 > Taro | 58 | 60 | $2^6 = 64$ | **/26** | `255.255.255.192` |
| **A14** | Navi > Switch8 > Yasuo, Miho, Kuma | 143 | 145 | $2^8 = 256$ | **/24** | `255.255.255.0` |
| **A15** | Tachibana > Switch9 > Collective, Ghost | 267 | 269 | $2^9 = 512$ | **/23** | `255.255.254.0` |
| **A16** | Tachibana > Deus | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A17** | Deus > Switch10 > Lilith, Specter | 99 | 101 | $2^7 = 128$ | **/25** | `255.255.255.128` |
| **A18** | Deus > Protocol7 | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A19** | Protocol7 > Switch11 > Chisa, Hodgeson | 33 | 35 | $2^6 = 64$ | **/26** | `255.255.255.192` |
| **A20** | Protocol7 > Knights | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A21** | Knights > Eiri | 3 | 5 | $2^3 = 8$ | **/29** | `255.255.255.248` |
| **A22** | Knights > Phantoma | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A23** | Phantoma > Switch12 > Semi | 15 | 17 | $2^5 = 32$ | **/27** | `255.255.255.224` |
| **A24** | Phantoma > Shibuya | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A25** | Shibuya > Switch13 > Lain, Mika | 62 | 64 | $2^6 = 64$ | **/26** | `255.255.255.192` |
| **TOTAL**| *Seluruh Jaringan* | **2814 Host** | | | **/19** | `255.255.224.0` |

---

## 3. Perhitungan Metode CIDR (GNS3)

### 3.1 Cara Menghitung Pohon Penggabungan (Bottom-Up)

Pohon CIDR dibangun secara bertahap dari daun ke akar:
1. Pasangkan dua subnet yang berdekatan atau memiliki relasi topologi.
2. Jumlahkan total kapasitas alamat dari kedua subnet:
   $$\text{Total Kapasitas} = 2^{(32 - P_1)} + 2^{(32 - P_2)}$$
3. Tentukan netmask hasil gabungan dengan mencari pangkat 2 terkecil yang dapat menampungnya:
   * **Contoh B1**: Menggabungkan `A6 (/22)` dan `A11 (/22)`.  
     $\text{Total} = 1024 + 1024 = 2048 \text{ IP} \rightarrow 2^{11} \rightarrow \mathbf{/21}$.
   * **Contoh B2**: Menggabungkan `A8 (/23)` dan `A7 (/26)`.  
     $\text{Total} = 512 + 64 = 576 \text{ IP} \rightarrow \text{Muat di } 1024 \text{ IP} (2^{10}) \rightarrow \mathbf{/22}$.
   * **Contoh B5**: Menggabungkan `A12 (/24)` dan `A14 (/24)`.  
     $\text{Total} = 256 + 256 = 512 \text{ IP} \rightarrow 2^9 \rightarrow \mathbf{/23}$.
   * **Contoh B13**: Menggabungkan `A1 (/25)` dan `A2 (/30)`.  
     $\text{Total} = 128 + 4 = 132 \text{ IP} \rightarrow \text{Muat di } 256 \text{ IP} (2^8) \rightarrow \mathbf{/24}$.

---

### 3.2 Tabel Hasil Penggabungan CIDR (Tahap I s.d. V)

Sesuai dengan sheet **`Penggabungan - CIDR`** pada file Excel `Spreadsheet_Modul_4_K20.xlsx`:

#### 🔹 Tahap I (Penggabungan Dasar)
| Subnet Hasil | Gabungan 1 | Prefix 1 | Gabungan 2 | Prefix 2 | Netmask Akhir |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **B1** | A6 | /22 | A11 | /22 | **/21** |
| **B2** | A8 | /23 | A7 | /26 | **/22** |
| **B3** | A3 | /29 | A9 | /29 | **/28** |
| **B4** | A10 | /30 | - | - | **/30** |
| **B5** | A12 | /24 | A14 | /24 | **/23** |
| **B6** | A13 | /26 | A4 | /30 | **/25** |
| **B7** | A15 | /23 | A17 | /25 | **/22** |
| **B8** | A19 | /26 | A25 | /26 | **/25** |
| **B9** | A23 | /27 | A21 | /29 | **/26** |
| **B10** | A5 | /30 | A16 | /30 | **/29** |
| **B11** | A18 | /30 | A20 | /30 | **/29** |
| **B12** | A22 | /30 | A24 | /30 | **/29** |
| **B13** | A1 | /25 | A2 | /30 | **/24** |

#### 🔹 Tahap II
| Subnet Hasil | Gabungan 1 | Prefix 1 | Gabungan 2 | Prefix 2 | Netmask Akhir |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **C1** | B1 | /21 | B2 | /22 | **/20** |
| **C2** | B5 | /23 | B6 | /25 | **/22** |
| **C3** | B7 | /22 | B8 | /25 | **/21** |
| **C4** | B9 | /26 | B10 | /29 | **/25** |
| **C5** | B13 | /24 | - | - | **/24** |

#### 🔹 Tahap III
| Subnet Hasil | Gabungan 1 | Prefix 1 | Gabungan 2 | Prefix 2 | Netmask Akhir |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **D1** | C1 | /20 | - | - | **/20** |
| **D2** | C3 | /21 | C4 | /25 | **/20** |
| **D3** | C2 | /22 | C5 | /24 | **/21** |

#### 🔹 Tahap IV
| Subnet Hasil | Gabungan 1 | Prefix 1 | Gabungan 2 | Prefix 2 | Netmask Akhir |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **E1** | D1 | /20 | - | - | **/20** |
| **E2** | D2 | /20 | D3 | /21 | **/20** |

#### 🔹 Tahap V (Akar Utama)
| Subnet Hasil | Gabungan 1 | Prefix 1 | Gabungan 2 | Prefix 2 | Netmask Akhir |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **F1 (Root)** | E1 | /20 | E2 | /20 | **/19** |

---

### 3.3 Cara Membagi Alamat IP CIDR (Top-Down)

Dari Root `192.221.0.0/19`, blok IP dibagi ke bawah:
1. **Akar `192.221.0.0/19`** dipecah menjadi dua blok `/20`:
   * **Cabang Kiri (`E1`)**: Mendapat alokasi `192.221.0.0/20` (`192.221.0.0` s.d. `192.221.15.255`).
   * **Cabang Kanan (`E2`)**: Mendapat alokasi `192.221.16.0/20` (`192.221.16.0` s.d. `192.221.31.255`).
2. **Di dalam `E1` (`192.221.0.0/20`)**:
   * Diberikan ke `B1` (`/21`) $\rightarrow$ `192.221.0.0/21`. Di dalamnya ada `A6` (`192.221.0.0/22`) dan `A11` (`192.221.4.0/22`).
   * Diberikan ke `B2` (`/22`) $\rightarrow$ `192.221.8.0/22`. Di dalamnya ada `A8` (`192.221.8.0/23`), `A7` (`192.221.10.0/26`), `A3` (`192.221.10.64/29`), `A9` (`192.221.10.72/29`), dan `A10` (`192.221.10.80/30`).
3. **Di dalam `E2` (`192.221.16.0/20`)**:
   * Menampung seluruh subnet Navi (`A12`, `A13`, `A14`, `A4`), Cyberia (`A1`, `A2`), serta jalur Tachibana s.d. Shibuya (`A15` s.d. `A25`).

---

### 3.4 Tabel Lengkap Pembagian IP CIDR

| Subnet | Network ID | Netmask | Broadcast | Range IP Usable | Gateway (Router) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **A1** | `192.221.24.0` | `255.255.255.128` (/25) | `192.221.24.127` | `192.221.24.1 - 192.221.24.126` | `192.221.24.1` (Cyberia) |
| **A2** | `192.221.24.128` | `255.255.255.252` (/30) | `192.221.24.131` | `192.221.24.129 - 192.221.24.130`| `192.221.24.129` (Cyberia) |
| **A3** | `192.221.10.64` | `255.255.255.248` (/29) | `192.221.10.71` | `192.221.10.65 - 192.221.10.70` | `192.221.10.65` (Wired) |
| **A4** | `192.221.18.64` | `255.255.255.252` (/30) | `192.221.18.67` | `192.221.18.65 - 192.221.18.66` | `192.221.18.65` (Wired) |
| **A5** | `192.221.23.40` | `255.255.255.252` (/30) | `192.221.23.43` | `192.221.23.41 - 192.221.23.42` | `192.221.23.41` (Wired) |
| **A6** | `192.221.0.0` | `255.255.252.0` (/22) | `192.221.3.255` | `192.221.0.1 - 192.221.3.254` | `192.221.0.1` (Psyche) |
| **A7** | `192.221.10.0` | `255.255.255.192` (/26) | `192.221.10.63` | `192.221.10.1 - 192.221.10.62` | `192.221.10.1` (Copland) |
| **A8** | `192.221.8.0` | `255.255.254.0` (/23) | `192.221.9.255` | `192.221.8.1 - 192.221.9.254` | `192.221.8.1` (Copland) |
| **A9** | `192.221.10.72` | `255.255.255.248` (/29) | `192.221.10.79` | `192.221.10.73 - 192.221.10.78` | `192.221.10.73` (Schumann) |
| **A10** | `192.221.10.80` | `255.255.255.252` (/30) | `192.221.10.83` | `192.221.10.81 - 192.221.10.82` | `192.221.10.81` (Schumann) |
| **A11** | `192.221.4.0` | `255.255.252.0` (/22) | `192.221.7.255` | `192.221.4.1 - 192.221.7.254` | `192.221.4.1` (Accela) |
| **A12** | `192.221.16.0` | `255.255.255.0` (/24) | `192.221.16.255` | `192.221.16.1 - 192.221.16.254` | `192.221.16.1` (Navi) |
| **A13** | `192.221.18.0` | `255.255.255.192` (/26) | `192.221.18.63` | `192.221.18.1 - 192.221.18.62` | `192.221.18.1` (Navi) |
| **A14** | `192.221.17.0` | `255.255.255.0` (/24) | `192.221.17.255` | `192.221.17.1 - 192.221.17.254` | `192.221.17.1` (Navi) |
| **A15** | `192.221.20.0` | `255.255.254.0` (/23) | `192.221.21.255` | `192.221.20.1 - 192.221.21.254` | `192.221.20.1` (Tachibana) |
| **A16** | `192.221.23.44` | `255.255.255.252` (/30) | `192.221.23.47` | `192.221.23.45 - 192.221.23.46` | `192.221.23.45` (Tachibana) |
| **A17** | `192.221.22.0` | `255.255.255.128` (/25) | `192.221.22.127` | `192.221.22.1 - 192.221.22.126` | `192.221.22.1` (Deus) |
| **A18** | `192.221.23.48` | `255.255.255.252` (/30) | `192.221.23.51` | `192.221.23.49 - 192.221.23.50` | `192.221.23.49` (Deus) |
| **A19** | `192.221.22.128` | `255.255.255.192` (/26) | `192.221.22.191` | `192.221.22.129 - 192.221.22.190`| `192.221.22.129` (Protocol7)|
| **A20** | `192.221.23.52` | `255.255.255.252` (/30) | `192.221.23.55` | `192.221.23.53 - 192.221.23.54` | `192.221.23.53` (Protocol7)|
| **A21** | `192.221.23.32` | `255.255.255.248` (/29) | `192.221.23.39` | `192.221.23.33 - 192.221.23.38` | `192.221.23.33` (Knights) |
| **A22** | `192.221.23.56` | `255.255.255.252` (/30) | `192.221.23.59` | `192.221.23.57 - 192.221.23.58` | `192.221.23.57` (Knights) |
| **A23** | `192.221.23.0` | `255.255.255.224` (/27) | `192.221.23.31` | `192.221.23.1 - 192.221.23.30` | `192.221.23.1` (Phantoma) |
| **A24** | `192.221.23.60` | `255.255.255.252` (/30) | `192.221.23.63` | `192.221.23.61 - 192.221.23.62` | `192.221.23.61` (Phantoma) |
| **A25** | `192.221.22.192` | `255.255.255.192` (/26) | `192.221.22.255` | `192.221.22.193 - 192.221.22.254`| `192.221.22.193` (Shibuya) |

---

## 4. Perhitungan Metode VLSM (Cisco Packet Tracer)

### 4.1 Cara Menghitung Alokasi VLSM (Host Terbesar ke Terkecil)
1. Seluruh subnet diurutkan descending berdasarkan kebutuhan IP.
2. IP pertama dimulai dari `192.221.0.0`.
3. Setiap subnet baru dimulai tepat pada angka `Broadcast sebelumnya + 1`.

### 4.2 Tabel Lengkap Pembagian IP VLSM

| Subnet | Network ID | Netmask | Broadcast | Range IP Usable |
| :---: | :--- | :--- | :--- | :--- |
| **A6** | `192.221.0.0` | `255.255.252.0` (/22) | `192.221.3.255` | `192.221.0.1 - 192.221.3.254` |
| **A11** | `192.221.4.0` | `255.255.252.0` (/22) | `192.221.7.255` | `192.221.4.1 - 192.221.7.254` |
| **A8** | `192.221.8.0` | `255.255.254.0` (/23) | `192.221.9.255` | `192.221.8.1 - 192.221.9.254` |
| **A15** | `192.221.10.0` | `255.255.254.0` (/23) | `192.221.11.255` | `192.221.10.1 - 192.221.11.254` |
| **A12** | `192.221.12.0` | `255.255.255.0` (/24) | `192.221.12.255` | `192.221.12.1 - 192.221.12.254` |
| **A14** | `192.221.13.0` | `255.255.255.0` (/24) | `192.221.13.255` | `192.221.13.1 - 192.221.13.254` |
| **A1** | `192.221.14.0` | `255.255.255.128` (/25) | `192.221.14.127` | `192.221.14.1 - 192.221.14.126` |
| **A17** | `192.221.14.128` | `255.255.255.128` (/25) | `192.221.14.255` | `192.221.14.129 - 192.221.14.254` |
| **A25** | `192.221.15.0` | `255.255.255.192` (/26) | `192.221.15.63` | `192.221.15.1 - 192.221.15.62` |
| **A13** | `192.221.15.64` | `255.255.255.192` (/26) | `192.221.15.127` | `192.221.15.65 - 192.221.15.126` |
| **A19** | `192.221.15.128` | `255.255.255.192` (/26) | `192.221.15.191` | `192.221.15.129 - 192.221.15.190` |
| **A7** | `192.221.15.192` | `255.255.255.192` (/26) | `192.221.15.255` | `192.221.15.193 - 192.221.15.254` |
| **A23** | `192.221.16.0` | `255.255.255.224` (/27) | `192.221.16.31` | `192.221.16.1 - 192.221.16.30` |
| **A3** | `192.221.16.32` | `255.255.255.248` (/29) | `192.221.16.39` | `192.221.16.33 - 192.221.16.38` |
| **A9** | `192.221.16.40` | `255.255.255.248` (/29) | `192.221.16.47` | `192.221.16.41 - 192.221.16.46` |
| **A21** | `192.221.16.48` | `255.255.255.248` (/29) | `192.221.16.55` | `192.221.16.49 - 192.221.16.54` |
| **A2** | `192.221.16.56` | `255.255.255.252` (/30) | `192.221.16.59` | `192.221.16.57 - 192.221.16.58` |
| **A4** | `192.221.16.60` | `255.255.255.252` (/30) | `192.221.16.63` | `192.221.16.61 - 192.221.16.62` |
| **A5** | `192.221.16.64` | `255.255.255.252` (/30) | `192.221.16.67` | `192.221.16.65 - 192.221.16.66` |
| **A10** | `192.221.16.68` | `255.255.255.252` (/30) | `192.221.16.71` | `192.221.16.69 - 192.221.16.70` |
| **A16** | `192.221.16.72` | `255.255.255.252` (/30) | `192.221.16.75` | `192.221.16.73 - 192.221.16.74` |
| **A18** | `192.221.16.76` | `255.255.255.252` (/30) | `192.221.16.79` | `192.221.16.77 - 192.221.16.78` |
| **A20** | `192.221.16.80` | `255.255.255.252` (/30) | `192.221.16.83` | `192.221.16.81 - 192.221.16.82` |
| **A22** | `192.221.16.84` | `255.255.255.252` (/30) | `192.221.16.87` | `192.221.16.85 - 192.221.16.86` |
| **A24** | `192.221.16.88` | `255.255.255.252` (/30) | `192.221.16.91` | `192.221.16.89 - 192.221.16.90` |

---

## 5. Panduan Langkah Demi Langkah Cara Konfigurasi di GNS3

### 5.1 Di Mana & Bagaimana Memasukkan Konfigurasi

Ada 2 berkas konfigurasi di setiap node:
1. **Berkas `/etc/network/interfaces`**: Berkas jaringan resmi Debian/Alpine yang langsung dibaca oleh sistem saat container pertama kali menyala.
2. **Berkas `/root/setup.sh`**: Berkas skrip otomasi yang wajib diletakkan di folder `/root` sesuai aturan Modul 4 Poin 5.

**Cara Memasukkan Script ke Console:**
1. Di GNS3, klik kanan pada node $\rightarrow$ **Console**.
2. Buat berkas: `cat << 'EOF' > /root/setup.sh`
3. Paste kode skrip di bawah ini, lalu ketik `EOF`.
4. Beri hak akses dan jalankan:
   ```bash
   chmod +x /root/setup.sh
   /root/setup.sh
   ```

---

### 5.2 Pengaturan Jumlah Adapter Router di GNS3

Sebelum menyambungkan kabel, ubah jumlah port adapter router (Klik kanan router saat Stop $\rightarrow$ **Configure** $\rightarrow$ tab **Network** $\rightarrow$ ubah **Adapters**):
* **Cyberia**: 3 adapters (`eth0` NAT, `eth1` Wired, `eth2` Switch1)
* **Wired**: 4 adapters (`eth0` Cyberia, `eth1` Tachibana, `eth2` Navi, `eth3` Switch10)
* **Navi**: 4 adapters (`eth0` Wired, `eth1` Switch6, `eth2` Switch7, `eth3` Switch8)
* **Copland**: 3 adapters (`eth0` Switch10, `eth1` Switch12, `eth2` Juri)
* **Schumann**: 3 adapters (`eth0` Switch10, `eth1` Accela, `eth2` Akashic)
* **Tachibana**: 3 adapters (`eth0` Wired, `eth1` Deus, `eth2` Switch5)
* **Deus**: 3 adapters (`eth0` Tachibana, `eth1` Protocol7, `eth2` Switch9)
* **Protocol7**: 3 adapters (`eth0` Deus, `eth1` Knights, `eth2` Switch8)
* **Knights**: 3 adapters (`eth0` Protocol7, `eth1` Phantoma, `eth2` Eiri)
* **Phantoma**: 3 adapters (`eth0` Knights, `eth1` Switch6, `eth2` Shibuya)
* **Psyche, Accela, Shibuya**: Masing-masing 2 adapters

---

### 5.3 Script Konfigurasi Lengkap Seluruh 13 Router

#### 1. Router `cyberia`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
udhcpc -i eth0
ip addr add 192.221.24.129/30 dev eth1
ip link set dev eth1 up
ip addr add 192.221.24.1/25 dev eth2
ip link set dev eth2 up
iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
# Rute Supernetting CIDR ke seluruh jaringan
ip route add 192.221.0.0/20 via 192.221.24.130
ip route add 192.221.16.0/20 via 192.221.24.130
```

#### 2. Router `wired`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.24.130/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.23.41/30 dev eth1
ip link set dev eth1 up
ip addr add 192.221.18.65/30 dev eth2
ip link set dev eth2 up
ip addr add 192.221.10.65/29 dev eth3
ip link set dev eth3 up
ip route add default via 192.221.24.129

# Rute ke Sayap Kiri
ip route add 192.221.0.0/22 via 192.221.10.66   # Psyche (A6)
ip route add 192.221.10.0/26 via 192.221.10.67  # Copland (A7)
ip route add 192.221.8.0/23 via 192.221.10.67   # Copland (A8)
ip route add 192.221.10.72/29 via 192.221.10.68 # Schumann (A9)
ip route add 192.221.10.80/30 via 192.221.10.68 # Schumann (A10)
ip route add 192.221.4.0/22 via 192.221.10.68   # Accela (A11 via Schumann)

# Rute ke Sayap Tengah (Navi)
ip route add 192.221.16.0/24 via 192.221.18.66  # A12
ip route add 192.221.18.0/26 via 192.221.18.66  # A13
ip route add 192.221.17.0/24 via 192.221.18.66  # A14

# Rute ke Sayap Kanan (Tachibana dkk)
ip route add 192.221.20.0/22 via 192.221.23.42  # A15
ip route add 192.221.22.0/23 via 192.221.23.42  # A16 s.d. A25
```

#### 3. Router `debinet-12` (Psyche)
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.10.66/29 dev eth0
ip link set dev eth0 up
ip addr add 192.221.0.1/22 dev eth1
ip link set dev eth1 up
ip route add default via 192.221.10.65
```

#### 4. Router `debinet-13` (Copland)
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.10.67/29 dev eth0
ip link set dev eth0 up
ip addr add 192.221.8.1/23 dev eth1
ip link set dev eth1 up
ip addr add 192.221.10.1/26 dev eth2
ip link set dev eth2 up
ip route add default via 192.221.10.65
```

#### 5. Router `schuman` (Schumann)
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.10.68/29 dev eth0
ip link set dev eth0 up
ip addr add 192.221.10.81/30 dev eth1
ip link set dev eth1 up
ip addr add 192.221.10.73/29 dev eth2
ip link set dev eth2 up
ip route add default via 192.221.10.65
ip route add 192.221.4.0/22 via 192.221.10.82
```

#### 6. Router `accela`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.10.82/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.4.1/22 dev eth1
ip link set dev eth1 up
ip route add default via 192.221.10.81
```

#### 7. Router `navi`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.18.66/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.16.1/24 dev eth1
ip link set dev eth1 up
ip addr add 192.221.18.1/26 dev eth2
ip link set dev eth2 up
ip addr add 192.221.17.1/24 dev eth3
ip link set dev eth3 up
ip route add default via 192.221.18.65
```

#### 8. Router `tachibana`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.23.42/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.23.45/30 dev eth1
ip link set dev eth1 up
ip addr add 192.221.20.1/23 dev eth2
ip link set dev eth2 up
ip route add default via 192.221.23.41
ip route add 192.221.22.0/23 via 192.221.23.46
```

#### 9. Router `deus`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.23.46/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.23.49/30 dev eth1
ip link set dev eth1 up
ip addr add 192.221.22.1/25 dev eth2
ip link set dev eth2 up
ip route add default via 192.221.23.45
ip route add 192.221.22.128/25 via 192.221.23.50
ip route add 192.221.23.0/26 via 192.221.23.50
```

#### 10. Router `protocol7`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.23.50/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.23.53/30 dev eth1
ip link set dev eth1 up
ip addr add 192.221.22.129/26 dev eth2
ip link set dev eth2 up
ip route add default via 192.221.23.49
ip route add 192.221.23.0/26 via 192.221.23.54
ip route add 192.221.22.192/26 via 192.221.23.54
```

#### 11. Router `knights`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.23.54/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.23.57/30 dev eth1
ip link set dev eth1 up
ip addr add 192.221.23.33/29 dev eth2
ip link set dev eth2 up
ip route add default via 192.221.23.53
ip route add 192.221.23.0/27 via 192.221.23.58
ip route add 192.221.23.60/30 via 192.221.23.58
ip route add 192.221.22.192/26 via 192.221.23.58
```

#### 12. Router `phantoma`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.23.58/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.23.1/27 dev eth1
ip link set dev eth1 up
ip addr add 192.221.23.61/30 dev eth2
ip link set dev eth2 up
ip route add default via 192.221.23.57
ip route add 192.221.22.192/26 via 192.221.23.62
```

#### 13. Router `shibuya`
```bash
#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.23.62/30 dev eth0
ip link set dev eth0 up
ip addr add 192.221.22.193/26 dev eth1
ip link set dev eth1 up
ip route add default via 192.221.23.61
```

---

### 5.4 Script Konfigurasi Lengkap Seluruh 25 Host

Setiap host cukup memiliki antarmuka `eth0` yang diarahkan ke IP gateway router di subnetnya:

| Nama Host | Subnet | IP Address & CIDR Prefix | Default Gateway Router | Script `/root/setup.sh` |
| :---: | :---: | :--- | :--- | :--- |
| **`myumyu`** | A1 | `192.221.24.2/25` | `192.221.24.1` | `ip addr add 192.221.24.2/25 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.24.1` |
| **`jj`** | A1 | `192.221.24.3/25` | `192.221.24.1` | `ip addr add 192.221.24.3/25 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.24.1` |
| **`kari`** | A6 | `192.221.0.2/22` | `192.221.0.1` | `ip addr add 192.221.0.2/22 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.0.1` |
| **`lin`** | A6 | `192.221.0.3/22` | `192.221.0.1` | `ip addr add 192.221.0.3/22 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.0.1` |
| **`juri`** | A7 | `192.221.10.2/26` | `192.221.10.1` | `ip addr add 192.221.10.2/26 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.10.1` |
| **`masayuki`** | A8 | `192.221.8.2/23` | `192.221.8.1` | `ip addr add 192.221.8.2/23 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.8.1` |
| **`akashic`** | A9 | `192.221.10.74/29` | `192.221.10.73` | `ip addr add 192.221.10.74/29 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.10.73` |
| **`omnipresence`** | A11 | `192.221.4.2/22` | `192.221.4.1` | `ip addr add 192.221.4.2/22 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.4.1` |
| **`denpa`** | A11 | `192.221.4.3/22` | `192.221.4.1` | `ip addr add 192.221.4.3/22 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.4.1` |
| **`alice`** | A12 | `192.221.16.2/24` | `192.221.16.1` | `ip addr add 192.221.16.2/24 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.16.1` |
| **`reika`** | A12 | `192.221.16.3/24` | `192.221.16.1` | `ip addr add 192.221.16.3/24 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.16.1` |
| **`taro`** | A13 | `192.221.18.2/26` | `192.221.18.1` | `ip addr add 192.221.18.2/26 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.18.1` |
| **`yasuo`** | A14 | `192.221.17.2/24` | `192.221.17.1` | `ip addr add 192.221.17.2/24 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.17.1` |
| **`miho`** | A14 | `192.221.17.3/24` | `192.221.17.1` | `ip addr add 192.221.17.3/24 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.17.1` |
| **`kuma`** | A14 | `192.221.17.4/24` | `192.221.17.1` | `ip addr add 192.221.17.4/24 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.17.1` |
| **`collective`** | A15 | `192.221.20.2/23` | `192.221.20.1` | `ip addr add 192.221.20.2/23 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.20.1` |
| **`ghost`** | A15 | `192.221.20.3/23` | `192.221.20.1` | `ip addr add 192.221.20.3/23 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.20.1` |
| **`lilith`** | A17 | `192.221.22.2/25` | `192.221.22.1` | `ip addr add 192.221.22.2/25 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.22.1` |
| **`specter`** | A17 | `192.221.22.3/25` | `192.221.22.1` | `ip addr add 192.221.22.3/25 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.22.1` |
| **`chisa`** | A19 | `192.221.22.130/26` | `192.221.22.129` | `ip addr add 192.221.22.130/26 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.22.129` |
| **`hodgeson`** | A19 | `192.221.22.131/26` | `192.221.22.129` | `ip addr add 192.221.22.131/26 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.22.129` |
| **`eiri`** | A21 | `192.221.23.34/29` | `192.221.23.33` | `ip addr add 192.221.23.34/29 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.23.33` |
| **`semi`** | A23 | `192.221.23.2/27` | `192.221.23.1` | `ip addr add 192.221.23.2/27 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.23.1` |
| **`lain`** | A25 | `192.221.22.194/26` | `192.221.22.193` | `ip addr add 192.221.22.194/26 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.22.193` |
| **`mika`** | A25 | `192.221.22.195/26` | `192.221.22.193` | `ip addr add 192.221.22.195/26 dev eth0 && ip link set dev eth0 up && ip route add default via 192.221.22.193` |

---

## 6. Pengujian Konektivitas & Panduan Demo Asisten

### 6.1 Skenario Pengujian Ping Antar-Node

Uji konektivitas dilakukan secara menyeluruh dari titik terjauh (`lain` di Subnet A25) melintasi 7 router (`Shibuya` $\rightarrow$ `Phantoma` $\rightarrow$ `Knights` $\rightarrow$ `Protocol7` $\rightarrow$ `Deus` $\rightarrow$ `Tachibana` $\rightarrow$ `Wired` $\rightarrow$ `Cyberia`):

```bash
# 1. Ping ke gateway lokal Shibuya
root@lain:~# ping -c 3 192.221.22.193
3 packets transmitted, 3 received, 0% packet loss

# 2. Ping ke node luar (JJ di Subnet A1 Cyberia)
root@lain:~# ping -c 3 192.221.24.3
3 packets transmitted, 3 received, 0% packet loss

# 3. Ping ke Sayap Kiri (Karl di Subnet A6 Psyche)
root@lain:~# ping -c 3 192.221.0.2
3 packets transmitted, 3 received, 0% packet loss

# 4. Ping ke Sayap Tengah (Alice di Subnet A12 Navi)
root@lain:~# ping -c 3 192.221.16.2
3 packets transmitted, 3 received, 0% packet loss
```

### 6.2 Uji Akses Internet (NAT Masquerade)
```bash
# Ping ke DNS Google melalui NAT Cyberia
root@lain:~# ping -c 3 8.8.8.8
3 packets transmitted, 3 received, 0% packet loss
```

---

### 6.3 FAQ & Panduan Menjawab Pertanyaan Asisten

**Q1: Bagaimana cara kalian menentukan dan menghitung pohon penggabungan CIDR?**
> *Jawab:*  
> Kami menyusunnya secara *Bottom-Up*. Seluruh 25 subnet dianalisis kapasitas host riil ditambah interface router dan bit network/broadcast. Dua subnet yang saling bertetangga dijumlahkan kapasitasnya, lalu dicari blok kelipatan pangkat dua terdekat yang mampu memuatnya (Tahap I menghasilkan B1 s.d. B13). Proses diulang hingga Tahap V yang menyatu pada Root `/19` (`192.221.0.0/19`).

**Q2: Mengapa di Cyberia dan Wired rute baliknya sangat sedikit dan ringkas?**
> *Jawab:*  
> Karena kami memanfaatkan fitur utama CIDR yaitu **Supernetting (Route Aggregation)**. Daripada memasukkan 23 baris rute satu per satu di router Cyberia, kami cukup meringkasnya menjadi dua blok `/20` (`192.221.0.0/20` dan `192.221.16.0/20`) yang mengarah ke router `Wired`. Ini menghemat memori router dan mempercepat lookup tabel routing.

**Q3: Di mana script konfigurasi diletakkan sesuai aturan Modul 4?**
> *Jawab:*  
> Kami menyimpannya secara otomatis di `/root/setup.sh` pada setiap node container Docker dan juga ditanamkan permanen di `/etc/network/interfaces` sehingga saat container reboot, seluruh IP dan routing langsung aktif secara otomatis.
