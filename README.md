# Laporan Resmi Praktikum Modul 4 Komunikasi Data & Jaringan Komputer 2026

## Gambaran Topologi di GNS3

![Gambaran Topologi di GNS3](img/topologi_gns3.png)

---

### Rumus Kebutuhan IP Riil (+ Router & +2)

Sesuai Peraturan Praktikum Modul 4 Poin 8:
$$\text{Kebutuhan Subnet} = \text{Jumlah Host Riil} + \text{Jumlah Interface Router pada Subnet Tersebut}$$

Untuk menentukan ukuran blok dan prefix:
$$\text{Total IP yang Harus Ditampung} = \text{Kebutuhan Subnet} + 2 \text{ (untuk Network ID dan Broadcast)}$$

Cari pangkat 2 terkecil ($2^n$) yang memenuhi:
$$2^n \ge \text{Total IP yang Harus Ditampung}$$
$$\text{Prefix (CIDR)} = 32 - n$$
$$\text{Subnet Mask (Oktet Terakhir)} = 256 - 2^n$$

---

### Tabel Rute Subnet A1 s.d. A25

| Subnet | Jalur Rute Topologi | Host Riil + Router | Total IP (+2) | Pangkat Terdekat ($2^n$) | Prefix Terpilih | Netmask Desimal |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **A1** | Cyberia > JJ, MyuMyu | 126 | 128 | $2^7 = 128$ | **/25** | `255.255.255.128` |
| **A2** | Cyberia > Wired | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A3** | Wired > Switch2 > Psyche, Copland, Schumann | 4 | 6 | $2^3 = 8$ | **/29** | `255.255.255.248` |
| **A4** | Wired > Navi | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A5** | Wired > Tachibana | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A6** | Psyche > Switch3 > Karl, Lin | 881 | 883 | $2^{10} = 1024$ | **/22** | `255.255.252.0` |
| **A7** | Copland > Juri | 32 | 34 | $2^6 = 64$ | **/26** | `255.255.255.192` |
| **A8** | Copland > Switch4 > Masayuki | 301 | 303 | $2^9 = 512$ | **/23** | `255.255.254.0` |
| **A9** | Schumann > Akashic | 4 | 6 | $2^3 = 8$ | **/29** | `255.255.255.248` |
| **A10** | Schumann > Accela | 2 | 4 | $2^2 = 4$ | **/30** | `255.255.255.252` |
| **A11** | Accela > Switch5 > Omnipresence, Denpa | 514 | 516 | $2^{10} = 1024$ | **/22** | `255.255.252.0` |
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
| **TOTAL** | *Seluruh Jaringan* | **2814 Host** | | | **/19** | `255.255.224.0` |

---

## 3. Perhitungan Metode CIDR (GNS3)

### Cara Menghitung Pohon Penggabungan (Bottom-Up)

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

### Tabel Hasil Penggabungan CIDR

#### 🔹 Tahap I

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

### Cara Menghitung Alamat IP CIDR (Top-Down)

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

### Tabel Pembagian IP CIDR

| Subnet | Network ID | Netmask | Broadcast | Range IP Usable | Gateway (Router) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **A1** | `192.221.24.0` | `255.255.255.128` (/25) | `192.221.24.127` | `192.221.24.1 - 192.221.24.126` | `192.221.24.1` (Cyberia) |
| **A2** | `192.221.24.128` | `255.255.255.252` (/30) | `192.221.24.131` | `192.221.24.129 - 192.221.24.130` | `192.221.24.129` (Cyberia) |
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
| **A19** | `192.221.22.128` | `255.255.255.192` (/26) | `192.221.22.191` | `192.221.22.129 - 192.221.22.190` | `192.221.22.129` (Protocol7) |
| **A20** | `192.221.23.52` | `255.255.255.252` (/30) | `192.221.23.55` | `192.221.23.53 - 192.221.23.54` | `192.221.23.53` (Protocol7) |
| **A21** | `192.221.23.32` | `255.255.255.248` (/29) | `192.221.23.39` | `192.221.23.33 - 192.221.23.38` | `192.221.23.33` (Knights) |
| **A22** | `192.221.23.56` | `255.255.255.252` (/30) | `192.221.23.59` | `192.221.23.57 - 192.221.23.58` | `192.221.23.57` (Knights) |
| **A23** | `192.221.23.0` | `255.255.255.224` (/27) | `192.221.23.31` | `192.221.23.1 - 192.221.23.30` | `192.221.23.1` (Phantoma) |
| **A24** | `192.221.23.60` | `255.255.255.252` (/30) | `192.221.23.63` | `192.221.23.61 - 192.221.23.62` | `192.221.23.61` (Phantoma) |
| **A25** | `192.221.22.192` | `255.255.255.192` (/26) | `192.221.22.255` | `192.221.22.193 - 192.221.22.254` | `192.221.22.193` (Shibuya) |

## Konfigurasi di GNS3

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

### Pengaturan Jumlah Adapter Router di GNS3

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

### Script Konfigurasi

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

### Script Konfigurasi 25 Host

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

## 6. Pengujian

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

### Uji Akses Internet (NAT Masquerade)

```bash
# Ping ke DNS Google melalui NAT Cyberia
root@lain:~# ping -c 3 8.8.8.8
3 packets transmitted, 3 received, 0% packet loss
```

---

## 4. Perhitungan Metode VLSM (CPT)

### Gambaran Topologi di Cisco Packet Tracer

![Gambaran Topologi di Cisco Packet Tracer](img/topology_cpt.png)

Topologi CPT dibangun identik dengan naskah soal, menggunakan perangkat berikut:

| Perangkat | Jumlah | Model | Keterangan |
| :--- | :---: | :--- | :--- |
| Router | 13 | Cisco **2811** + modul `NM-2FE2W` | Modul menambah `Fa1/0` dan `Fa1/1` sehingga setiap router memiliki 4 port FastEthernet |
| Switch | 13 | `Switch-PT` | `Switch1` s.d. `Switch13`, satu per LAN |
| Cloud | 1 | `Cloud-PT` (`Cloud0`) | Terhubung ke `Cyberia` melalui port `Ethernet6` |
| End Device | 25 | `PC-PT`, `Laptop-PT`, `Server-PT` | Sesuai jumlah host pada naskah soal |

**Jenis kabel yang digunakan:**

| Koneksi | Jenis Kabel |
| :--- | :--- |
| Router $\rightarrow$ Switch | Copper Straight-Through |
| Switch $\rightarrow$ End Device | Copper Straight-Through |
| Router $\rightarrow$ Router | Copper Cross-Over |
| Router $\rightarrow$ End Device langsung (tanpa switch) | Copper Cross-Over |
| Router $\rightarrow$ Cloud | Copper Straight-Through |

> Catatan: `Copland > Juri`, `Schumann > Akashic`, dan `Knights > Eiri` tidak melewati switch sesuai naskah, sehingga memakai kabel cross-over karena kedua ujungnya berperan sebagai perangkat MDI.

---

### Cara Menghitung VLSM (Top-Down, Terbesar ke Terkecil)

Berbeda dengan CIDR yang bekerja *bottom-up* (menggabungkan subnet), VLSM bekerja **top-down**: seluruh subnet diurutkan dari kebutuhan terbesar ke terkecil, lalu setiap subnet langsung diberi blok sebesar yang ia butuhkan. Tidak ada penggabungan dan tidak ada blok cadangan di dalam ruang alamat.

Langkah perhitungan:

1. Hitung kebutuhan riil setiap subnet (sesuai Peraturan Poin 8): $\text{Host Riil} + \text{Interface Router}$.
2. Tambahkan 2 alamat untuk Network ID dan Broadcast.
3. Cari pangkat 2 terkecil yang memenuhi $2^n \ge \text{Total}$, lalu $\text{Prefix} = 32 - n$.
4. Urutkan seluruh subnet dari $2^n$ terbesar ke terkecil.
5. Alokasikan blok secara **berurutan dan bersambung** mulai dari `192.221.0.0`. Setiap blok harus sejajar (*aligned*) dengan ukurannya sendiri, sehingga alamat pertama blok selalu kelipatan dari ukuran blok tersebut. Dengan aturan ini tidak ada satu pun alamat yang terbuang di antara blok.

**Contoh perhitungan:**

* **`A6` (Psyche > Switch3 > Karl, Lin)**: $700 + 180 + 1 = 881$ host, ditambah 2 menjadi $883$.
  $2^{10} = 1024 \ge 883 \rightarrow \text{Prefix} = 32 - 10 = \mathbf{/22}$.
  Ukuran blok $= 1024$ alamat $=$ 4 blok `/24`, sehingga alamat harus kelipatan 4 pada oktet ketiga $\rightarrow$ `192.221.0.0/22`.
* **`A2` (Cyberia > Wired)**: hanya 2 interface router, ditambah 2 menjadi $4$.
  $2^2 = 4 \ge 4 \rightarrow \text{Prefix} = 32 - 2 = \mathbf{/30}$.

Setelah seluruh 25 subnet dialokasikan, ruang terpakai adalah `192.221.0.0` s.d. `192.221.16.91` dengan total **4188 alamat** untuk kebutuhan **2814 alamat**, dan alamat bebas berikutnya adalah `192.221.16.92`. Seluruh alokasi berada di dalam blok `192.221.0.0/19`, sama seperti total pada tabel rute.

---

### Tabel Urutan Alokasi VLSM

| Urutan | Subnet | Jalur Rute | Host Riil + Router | Total (+2) | $2^n$ | Prefix |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | **A6** | Psyche > Switch3 > Karl, Lin | 881 | 883 | $2^{10} = 1024$ | **/22** |
| 2 | **A11** | Accela > Switch5 > Omnipresence, Denpa | 514 | 516 | $2^{10} = 1024$ | **/22** |
| 3 | **A8** | Copland > Switch4 > Masayuki | 301 | 303 | $2^9 = 512$ | **/23** |
| 4 | **A15** | Tachibana > Switch9 > Collective, Ghost | 267 | 269 | $2^9 = 512$ | **/23** |
| 5 | **A12** | Navi > Switch6 > Alice, Reika | 254 | 256 | $2^8 = 256$ | **/24** |
| 6 | **A14** | Navi > Switch8 > Yasuo, Miho, Kuma | 143 | 145 | $2^8 = 256$ | **/24** |
| 7 | **A1** | Cyberia > Switch1 > JJ, MyuMyu | 126 | 128 | $2^7 = 128$ | **/25** |
| 8 | **A17** | Deus > Switch10 > Lilith, Specter | 99 | 101 | $2^7 = 128$ | **/25** |
| 9 | **A25** | Shibuya > Switch13 > Lain, Mika | 62 | 64 | $2^6 = 64$ | **/26** |
| 10 | **A13** | Navi > Switch7 > Taro | 58 | 60 | $2^6 = 64$ | **/26** |
| 11 | **A19** | Protocol7 > Switch11 > Chisa, Hodgeson | 33 | 35 | $2^6 = 64$ | **/26** |
| 12 | **A7** | Copland > Juri | 32 | 34 | $2^6 = 64$ | **/26** |
| 13 | **A23** | Phantoma > Switch12 > Semi | 15 | 17 | $2^5 = 32$ | **/27** |
| 14 | **A3** | Wired > Switch2 > Psyche, Copland, Schumann | 4 | 6 | $2^3 = 8$ | **/29** |
| 15 | **A9** | Schumann > Akashic | 4 | 6 | $2^3 = 8$ | **/29** |
| 16 | **A21** | Knights > Eiri | 4 | 6 | $2^3 = 8$ | **/29** |
| 17 | **A2** | Cyberia > Wired | 2 | 4 | $2^2 = 4$ | **/30** |
| 18 | **A4** | Wired > Navi | 2 | 4 | $2^2 = 4$ | **/30** |
| 19 | **A5** | Wired > Tachibana | 2 | 4 | $2^2 = 4$ | **/30** |
| 20 | **A10** | Schumann > Accela | 2 | 4 | $2^2 = 4$ | **/30** |
| 21 | **A16** | Tachibana > Deus | 2 | 4 | $2^2 = 4$ | **/30** |
| 22 | **A18** | Deus > Protocol7 | 2 | 4 | $2^2 = 4$ | **/30** |
| 23 | **A20** | Protocol7 > Knights | 2 | 4 | $2^2 = 4$ | **/30** |
| 24 | **A22** | Knights > Phantoma | 2 | 4 | $2^2 = 4$ | **/30** |
| 25 | **A24** | Phantoma > Shibuya | 2 | 4 | $2^2 = 4$ | **/30** |

> Subnet dengan kebutuhan sama (misal sesama `/30`) disusun mengikuti urutan jalur topologi agar hasil alokasinya tetap berurutan dari Cyberia menuju Shibuya.

---

### Tabel Pembagian IP VLSM

| Subnet | Network ID | Netmask | Broadcast | Range IP Usable | Gateway (Router) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **A6** | `192.221.0.0` | `255.255.252.0` (/22) | `192.221.3.255` | `192.221.0.1 - 192.221.3.254` | `192.221.0.1` (Psyche) |
| **A11** | `192.221.4.0` | `255.255.252.0` (/22) | `192.221.7.255` | `192.221.4.1 - 192.221.7.254` | `192.221.4.1` (Accela) |
| **A8** | `192.221.8.0` | `255.255.254.0` (/23) | `192.221.9.255` | `192.221.8.1 - 192.221.9.254` | `192.221.8.1` (Copland) |
| **A15** | `192.221.10.0` | `255.255.254.0` (/23) | `192.221.11.255` | `192.221.10.1 - 192.221.11.254` | `192.221.10.1` (Tachibana) |
| **A12** | `192.221.12.0` | `255.255.255.0` (/24) | `192.221.12.255` | `192.221.12.1 - 192.221.12.254` | `192.221.12.1` (Navi) |
| **A14** | `192.221.13.0` | `255.255.255.0` (/24) | `192.221.13.255` | `192.221.13.1 - 192.221.13.254` | `192.221.13.1` (Navi) |
| **A1** | `192.221.14.0` | `255.255.255.128` (/25) | `192.221.14.127` | `192.221.14.1 - 192.221.14.126` | `192.221.14.1` (Cyberia) |
| **A17** | `192.221.14.128` | `255.255.255.128` (/25) | `192.221.14.255` | `192.221.14.129 - 192.221.14.254` | `192.221.14.129` (Deus) |
| **A25** | `192.221.15.0` | `255.255.255.192` (/26) | `192.221.15.63` | `192.221.15.1 - 192.221.15.62` | `192.221.15.1` (Shibuya) |
| **A13** | `192.221.15.64` | `255.255.255.192` (/26) | `192.221.15.127` | `192.221.15.65 - 192.221.15.126` | `192.221.15.65` (Navi) |
| **A19** | `192.221.15.128` | `255.255.255.192` (/26) | `192.221.15.191` | `192.221.15.129 - 192.221.15.190` | `192.221.15.129` (Protocol7) |
| **A7** | `192.221.15.192` | `255.255.255.192` (/26) | `192.221.15.255` | `192.221.15.193 - 192.221.15.254` | `192.221.15.193` (Copland) |
| **A23** | `192.221.16.0` | `255.255.255.224` (/27) | `192.221.16.31` | `192.221.16.1 - 192.221.16.30` | `192.221.16.1` (Phantoma) |
| **A3** | `192.221.16.32` | `255.255.255.248` (/29) | `192.221.16.39` | `192.221.16.33 - 192.221.16.38` | `192.221.16.33` (Wired) / `.34` Psyche / `.35` Copland / `.36` Schumann |
| **A9** | `192.221.16.40` | `255.255.255.248` (/29) | `192.221.16.47` | `192.221.16.41 - 192.221.16.46` | `192.221.16.41` (Schumann) |
| **A21** | `192.221.16.48` | `255.255.255.248` (/29) | `192.221.16.55` | `192.221.16.49 - 192.221.16.54` | `192.221.16.49` (Knights) |
| **A2** | `192.221.16.56` | `255.255.255.252` (/30) | `192.221.16.59` | `192.221.16.57 - 192.221.16.58` | `192.221.16.57` (Cyberia) / `.58` Wired |
| **A4** | `192.221.16.60` | `255.255.255.252` (/30) | `192.221.16.63` | `192.221.16.61 - 192.221.16.62` | `192.221.16.61` (Wired) / `.62` Navi |
| **A5** | `192.221.16.64` | `255.255.255.252` (/30) | `192.221.16.67` | `192.221.16.65 - 192.221.16.66` | `192.221.16.65` (Wired) / `.66` Tachibana |
| **A10** | `192.221.16.68` | `255.255.255.252` (/30) | `192.221.16.71` | `192.221.16.69 - 192.221.16.70` | `192.221.16.69` (Schumann) / `.70` Accela |
| **A16** | `192.221.16.72` | `255.255.255.252` (/30) | `192.221.16.75` | `192.221.16.73 - 192.221.16.74` | `192.221.16.73` (Tachibana) / `.74` Deus |
| **A18** | `192.221.16.76` | `255.255.255.252` (/30) | `192.221.16.79` | `192.221.16.77 - 192.221.16.78` | `192.221.16.77` (Deus) / `.78` Protocol7 |
| **A20** | `192.221.16.80` | `255.255.255.252` (/30) | `192.221.16.83` | `192.221.16.81 - 192.221.16.82` | `192.221.16.81` (Protocol7) / `.82` Knights |
| **A22** | `192.221.16.84` | `255.255.255.252` (/30) | `192.221.16.87` | `192.221.16.85 - 192.221.16.86` | `192.221.16.85` (Knights) / `.86` Phantoma |
| **A24** | `192.221.16.88` | `255.255.255.252` (/30) | `192.221.16.91` | `192.221.16.89 - 192.221.16.90` | `192.221.16.89` (Phantoma) / `.90` Shibuya |

Alamat gateway pada LAN selalu diambil dari alamat usable pertama, sedangkan pada link point-to-point `/30` kedua alamat usable dipakai oleh kedua router yang berhadapan (tidak ada gateway).

---

## 5. Konfigurasi di Cisco Packet Tracer

### Modul Router dan Penomoran Interface

Router `2811` hanya memiliki 2 port FastEthernet bawaan (`Fa0/0`, `Fa0/1`), sedangkan beberapa router pada topologi ini membutuhkan 3 hingga 4 koneksi. Karena itu dipasang modul **`NM-2FE2W`** pada slot `1` di seluruh 13 router, sehingga penomoran interface menjadi:

| Interface | Asal | Keterangan |
| :--- | :--- | :--- |
| `FastEthernet0/0`, `FastEthernet0/1` | Bawaan router | 2 port pertama |
| `FastEthernet1/0`, `FastEthernet1/1` | Modul `NM-2FE2W` | 2 port tambahan |

Pemasangan modul mengharuskan router dimatikan (power cycle) terlebih dahulu, lalu dinyalakan kembali **sebelum** konfigurasi IP diberikan.

---

### Konfigurasi Interface dan Static Routing

Routing pada CPT menggunakan **static routing murni** tanpa protokol dinamis. Desainnya mengikuti bentuk topologi yang berupa pohon (*tree*) dengan `Wired` sebagai pusat distribusi dan `Cyberia` sebagai satu-satunya gerbang keluar. Tiga aturan yang dipakai:

1. **Connected route** terbentuk otomatis dari perintah `ip address` + `no shutdown`.
2. **Setiap router cabang** diberi satu *default route* (`0.0.0.0/0`) yang menunjuk ke IP router di atasnya (hulu).
3. **Setiap router transit** diberi *default route* ke hulu **dan** rute spesifik (`ip route`) ke setiap subnet di bawahnya.

Dengan pola ini setiap subnet memiliki jalur pergi **dan** jalur balik, sehingga seluruh node saling terhubung. Total entri rute statis yang terpasang adalah **52 baris** untuk 25 subnet, jauh lebih ringkas dibanding tabel statis penuh (*full mesh*) yang membutuhkan sekitar 288 baris (13 router $\times$ 25 subnet, dikurangi 37 subnet yang terhubung langsung).

```ios
! ==================== 1. Cyberia ====================
enable
configure terminal
hostname Cyberia
interface FastEthernet0/0
 description To Cloud0 (Ethernet6)
 no shutdown
interface FastEthernet0/1
 ip address 192.221.14.1 255.255.255.128
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.57 255.255.255.252
 no shutdown
! Rute supernet ke seluruh jaringan internal via Wired
ip route 192.221.0.0 255.255.0.0 192.221.16.58
end
write memory
```

```ios
! ==================== 2. Wired (pusat distribusi) ====================
enable
configure terminal
hostname Wired
interface FastEthernet0/0
 ip address 192.221.16.58 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.16.33 255.255.255.248
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.61 255.255.255.252
 no shutdown
interface FastEthernet1/1
 ip address 192.221.16.65 255.255.255.252
 no shutdown
! Default route ke Cyberia
ip route 0.0.0.0 0.0.0.0 192.221.16.57
! Sayap kiri (via Switch2)
ip route 192.221.0.0 255.255.252.0 192.221.16.34
ip route 192.221.8.0 255.255.254.0 192.221.16.35
ip route 192.221.15.192 255.255.255.192 192.221.16.35
ip route 192.221.4.0 255.255.252.0 192.221.16.36
ip route 192.221.16.40 255.255.255.248 192.221.16.36
ip route 192.221.16.68 255.255.255.252 192.221.16.36
! Sayap tengah (Navi)
ip route 192.221.12.0 255.255.255.0 192.221.16.62
ip route 192.221.13.0 255.255.255.0 192.221.16.62
ip route 192.221.15.64 255.255.255.192 192.221.16.62
! Sayap kanan (Tachibana s.d. Shibuya)
ip route 192.221.10.0 255.255.254.0 192.221.16.66
ip route 192.221.14.128 255.255.255.128 192.221.16.66
ip route 192.221.15.0 255.255.255.192 192.221.16.66
ip route 192.221.15.128 255.255.255.192 192.221.16.66
ip route 192.221.16.0 255.255.255.224 192.221.16.66
ip route 192.221.16.48 255.255.255.248 192.221.16.66
! Agregasi link point-to-point (A16 + A18 = /29, A20 + A22 + A24 = /28)
ip route 192.221.16.72 255.255.255.248 192.221.16.66
ip route 192.221.16.80 255.255.255.240 192.221.16.66
end
write memory
```

```ios
! ==================== 3. Psyche ====================
enable
configure terminal
hostname Psyche
interface FastEthernet0/0
 ip address 192.221.16.34 255.255.255.248
 no shutdown
interface FastEthernet0/1
 ip address 192.221.0.1 255.255.252.0
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.33
end
write memory
```

```ios
! ==================== 4. Copland ====================
enable
configure terminal
hostname Copland
interface FastEthernet0/0
 ip address 192.221.16.35 255.255.255.248
 no shutdown
interface FastEthernet0/1
 ip address 192.221.15.193 255.255.255.192
 no shutdown
interface FastEthernet1/0
 ip address 192.221.8.1 255.255.254.0
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.33
end
write memory
```

```ios
! ==================== 5. Schumann ====================
enable
configure terminal
hostname Schumann
interface FastEthernet0/0
 ip address 192.221.16.36 255.255.255.248
 no shutdown
interface FastEthernet0/1
 ip address 192.221.16.41 255.255.255.248
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.69 255.255.255.252
 no shutdown
ip route 192.221.4.0 255.255.252.0 192.221.16.70
ip route 0.0.0.0 0.0.0.0 192.221.16.33
end
write memory
```

```ios
! ==================== 6. Accela ====================
enable
configure terminal
hostname Accela
interface FastEthernet0/0
 ip address 192.221.16.70 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.4.1 255.255.252.0
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.69
end
write memory
```

```ios
! ==================== 7. Navi ====================
enable
configure terminal
hostname Navi
interface FastEthernet0/0
 ip address 192.221.16.62 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.12.1 255.255.255.0
 no shutdown
interface FastEthernet1/0
 ip address 192.221.15.65 255.255.255.192
 no shutdown
interface FastEthernet1/1
 ip address 192.221.13.1 255.255.255.0
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.61
end
write memory
```

```ios
! ==================== 8. Tachibana ====================
enable
configure terminal
hostname Tachibana
interface FastEthernet0/0
 ip address 192.221.16.66 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.10.1 255.255.254.0
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.73 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.65
ip route 192.221.14.128 255.255.255.128 192.221.16.74
ip route 192.221.15.0 255.255.255.192 192.221.16.74
ip route 192.221.15.128 255.255.255.192 192.221.16.74
ip route 192.221.16.0 255.255.255.224 192.221.16.74
ip route 192.221.16.48 255.255.255.248 192.221.16.74
ip route 192.221.16.76 255.255.255.252 192.221.16.74
ip route 192.221.16.80 255.255.255.240 192.221.16.74
end
write memory
```

```ios
! ==================== 9. Deus ====================
enable
configure terminal
hostname Deus
interface FastEthernet0/0
 ip address 192.221.16.74 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.14.129 255.255.255.128
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.77 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.73
ip route 192.221.15.0 255.255.255.192 192.221.16.78
ip route 192.221.15.128 255.255.255.192 192.221.16.78
ip route 192.221.16.0 255.255.255.224 192.221.16.78
ip route 192.221.16.48 255.255.255.248 192.221.16.78
ip route 192.221.16.80 255.255.255.240 192.221.16.78
end
write memory
```

```ios
! ==================== 10. Protocol7 ====================
enable
configure terminal
hostname Protocol7
interface FastEthernet0/0
 ip address 192.221.16.78 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.15.129 255.255.255.192
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.81 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.77
ip route 192.221.15.0 255.255.255.192 192.221.16.82
ip route 192.221.16.0 255.255.255.224 192.221.16.82
ip route 192.221.16.48 255.255.255.248 192.221.16.82
ip route 192.221.16.84 255.255.255.252 192.221.16.82
ip route 192.221.16.88 255.255.255.252 192.221.16.82
end
write memory
```

```ios
! ==================== 11. Knights ====================
enable
configure terminal
hostname Knights
interface FastEthernet0/0
 ip address 192.221.16.82 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.16.49 255.255.255.248
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.85 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.81
ip route 192.221.15.0 255.255.255.192 192.221.16.86
ip route 192.221.16.0 255.255.255.224 192.221.16.86
ip route 192.221.16.88 255.255.255.252 192.221.16.86
end
write memory
```

```ios
! ==================== 12. Phantoma ====================
enable
configure terminal
hostname Phantoma
interface FastEthernet0/0
 ip address 192.221.16.86 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.16.1 255.255.255.224
 no shutdown
interface FastEthernet1/0
 ip address 192.221.16.89 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.85
ip route 192.221.15.0 255.255.255.192 192.221.16.90
end
write memory
```

```ios
! ==================== 13. Shibuya ====================
enable
configure terminal
hostname Shibuya
interface FastEthernet0/0
 ip address 192.221.16.90 255.255.255.252
 no shutdown
interface FastEthernet0/1
 ip address 192.221.15.1 255.255.255.192
 no shutdown
ip route 0.0.0.0 0.0.0.0 192.221.16.89
end
write memory
```

**Catatan urutan eksekusi:** interface harus sudah `no shutdown` sebelum rute statis dimasukkan. Rute statis yang *next-hop*-nya belum dapat dijangkau melalui interface yang *up* tidak akan dipasang ke tabel routing (akan muncul `Gateway of last resort is not set`), sehingga rute perlu dimasukkan ulang setelah interface aktif.

---

### Konfigurasi 25 Host

IP host diisi melalui **Desktop > IP Configuration** pada setiap end device (atau `ipconfig` di Command Prompt). Seluruh host memakai `FastEthernet0`.

| Nama Host | Tipe | Subnet | IP Address | Subnet Mask | Default Gateway |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **`Karl`** | Server-PT | A6 | `192.221.0.2` | `255.255.252.0` | `192.221.0.1` |
| **`Lin`** | Server-PT | A6 | `192.221.0.3` | `255.255.252.0` | `192.221.0.1` |
| **`Omnipresence`** | PC-PT | A11 | `192.221.4.2` | `255.255.252.0` | `192.221.4.1` |
| **`Denpa`** | Laptop-PT | A11 | `192.221.4.3` | `255.255.252.0` | `192.221.4.1` |
| **`Masayuki`** | Laptop-PT | A8 | `192.221.8.2` | `255.255.254.0` | `192.221.8.1` |
| **`Collective`** | Server-PT | A15 | `192.221.10.2` | `255.255.254.0` | `192.221.10.1` |
| **`Ghost`** | PC-PT | A15 | `192.221.10.3` | `255.255.254.0` | `192.221.10.1` |
| **`Alice`** | Laptop-PT | A12 | `192.221.12.2` | `255.255.255.0` | `192.221.12.1` |
| **`Reika`** | PC-PT | A12 | `192.221.12.3` | `255.255.255.0` | `192.221.12.1` |
| **`Yasuo`** | PC-PT | A14 | `192.221.13.2` | `255.255.255.0` | `192.221.13.1` |
| **`Miho`** | Laptop-PT | A14 | `192.221.13.3` | `255.255.255.0` | `192.221.13.1` |
| **`Kuma`** | Server-PT | A14 | `192.221.13.4` | `255.255.255.0` | `192.221.13.1` |
| **`JJ`** | PC-PT | A1 | `192.221.14.2` | `255.255.255.128` | `192.221.14.1` |
| **`MyuMyu`** | Laptop-PT | A1 | `192.221.14.3` | `255.255.255.128` | `192.221.14.1` |
| **`Lilith`** | Laptop-PT | A17 | `192.221.14.130` | `255.255.255.128` | `192.221.14.129` |
| **`Specter`** | PC-PT | A17 | `192.221.14.131` | `255.255.255.128` | `192.221.14.129` |
| **`Lain`** | Laptop-PT | A25 | `192.221.15.2` | `255.255.255.192` | `192.221.15.1` |
| **`Mika`** | PC-PT | A25 | `192.221.15.3` | `255.255.255.192` | `192.221.15.1` |
| **`Taro`** | PC-PT | A13 | `192.221.15.66` | `255.255.255.192` | `192.221.15.65` |
| **`Chisa`** | Laptop-PT | A19 | `192.221.15.130` | `255.255.255.192` | `192.221.15.129` |
| **`Hodgeson`** | PC-PT | A19 | `192.221.15.131` | `255.255.255.192` | `192.221.15.129` |
| **`Juri`** | Laptop-PT | A7 | `192.221.15.194` | `255.255.255.192` | `192.221.15.193` |
| **`Semi`** | PC-PT | A23 | `192.221.16.2` | `255.255.255.224` | `192.221.16.1` |
| **`Akashic`** | Server-PT | A9 | `192.221.16.42` | `255.255.255.248` | `192.221.16.41` |
| **`Eiri`** | Server-PT | A21 | `192.221.16.50` | `255.255.255.248` | `192.221.16.49` |

---

## 7. Pengujian di Cisco Packet Tracer

Pengujian dilakukan dari Command Prompt pada host, sehingga sekaligus membuktikan bahwa gateway, tabel routing setiap router, dan jalur balik (*return path*) bekerja. Nilai **TTL** pada balasan ICMP dipakai sebagai bukti jumlah hop yang dilalui: TTL awal 128, berkurang satu setiap kali melewati router.

### Uji Konektivitas Antar Subnet

Perintah yang dijalankan pada masing-masing host:

```
ping 192.221.14.2      # dari Karl   (A6)  ke JJ   (A1)
ping 192.221.15.2      # dari Karl   (A6)  ke Lain (A25)
ping 192.221.4.2       # dari Lain   (A25) ke Omnipresence (A11)
ping 192.221.8.2       # dari Alice  (A12) ke Masayuki (A8)
```

| Pengujian | Jalur yang Dilalui | Hasil | TTL Balasan |
| :--- | :--- | :---: | :---: |
| Karl $\rightarrow$ JJ | Psyche $\rightarrow$ Wired $\rightarrow$ Cyberia | 0% loss | 125 |
| Karl $\rightarrow$ Lain | Psyche $\rightarrow$ Wired $\rightarrow$ Tachibana $\rightarrow$ Deus $\rightarrow$ Protocol7 $\rightarrow$ Knights $\rightarrow$ Phantoma $\rightarrow$ Shibuya | 0% loss | 120 |
| Lain $\rightarrow$ Omnipresence | Shibuya $\rightarrow$ Phantoma $\rightarrow$ Knights $\rightarrow$ Protocol7 $\rightarrow$ Deus $\rightarrow$ Tachibana $\rightarrow$ Wired $\rightarrow$ Schumann $\rightarrow$ Accela | 0% loss | 119 |
| Alice $\rightarrow$ Masayuki | Navi $\rightarrow$ Wired $\rightarrow$ Copland | 0% loss | 125 |

Nilai TTL cocok dengan jumlah hop pada desain routing ($128 - \text{jumlah router}$), sehingga dapat dipastikan paket benar-benar melewati jalur yang dirancang dan tidak terjadi *loop*.

Verifikasi tabel routing dilakukan pada router pusat `Wired`, karena seluruh trafik antar-sayap melewatinya. Tabel berikut adalah isi tabel routing yang terbentuk dari konfigurasi di atas:

| Prefix Tujuan | Sumber Rute | Next Hop |
| :--- | :---: | :--- |
| `192.221.16.32/29` | C (connected) | `FastEthernet0/1` |
| `192.221.16.56/30` | C (connected) | `FastEthernet0/0` |
| `192.221.16.60/30` | C (connected) | `FastEthernet1/0` |
| `192.221.16.64/30` | C (connected) | `FastEthernet1/1` |
| `192.221.0.0/22` (A6) | S (static) | `192.221.16.34` (Psyche) |
| `192.221.8.0/23` (A8) | S (static) | `192.221.16.35` (Copland) |
| `192.221.15.192/26` (A7) | S (static) | `192.221.16.35` (Copland) |
| `192.221.4.0/22` (A11) | S (static) | `192.221.16.36` (Schumann) |
| `192.221.16.40/29` (A9) | S (static) | `192.221.16.36` (Schumann) |
| `192.221.16.68/30` (A10) | S (static) | `192.221.16.36` (Schumann) |
| `192.221.12.0/24` (A12) | S (static) | `192.221.16.62` (Navi) |
| `192.221.13.0/24` (A14) | S (static) | `192.221.16.62` (Navi) |
| `192.221.15.64/26` (A13) | S (static) | `192.221.16.62` (Navi) |
| `192.221.10.0/23` (A15) | S (static) | `192.221.16.66` (Tachibana) |
| `192.221.14.128/25` (A17) | S (static) | `192.221.16.66` (Tachibana) |
| `192.221.15.0/26` (A25) | S (static) | `192.221.16.66` (Tachibana) |
| `192.221.15.128/26` (A19) | S (static) | `192.221.16.66` (Tachibana) |
| `192.221.16.0/27` (A23) | S (static) | `192.221.16.66` (Tachibana) |
| `192.221.16.48/29` (A21) | S (static) | `192.221.16.66` (Tachibana) |
| `192.221.16.72/29` (A16 + A18) | S (static, agregat) | `192.221.16.66` (Tachibana) |
| `192.221.16.80/28` (A20 + A22 + A24) | S (static, agregat) | `192.221.16.66` (Tachibana) |
| `0.0.0.0/0` | S* (default) | `192.221.16.57` (Cyberia) |

Seluruh konfigurasi disimpan dengan `write memory` pada setiap router agar tetap tersimpan setelah perangkat di-*restart*.

---
