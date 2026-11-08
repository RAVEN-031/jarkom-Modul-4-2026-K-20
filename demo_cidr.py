import sys

SUBNETS = [
    ("A1", "Cyberia > JJ, MyuMyu", 126, 128, "/25", "255.255.255.128", "192.221.24.0", "192.221.24.127", "192.221.24.1 - 192.221.24.126"),
    ("A2", "Cyberia > Wired", 2, 4, "/30", "255.255.255.252", "192.221.24.128", "192.221.24.131", "192.221.24.129 - 192.221.24.130"),
    ("A3", "Wired > Switch2 > Psyche, Copland, Schumann", 4, 8, "/29", "255.255.255.248", "192.221.10.64", "192.221.10.71", "192.221.10.65 - 192.221.10.70"),
    ("A4", "Wired > Navi", 2, 4, "/30", "255.255.255.252", "192.221.18.64", "192.221.18.67", "192.221.18.65 - 192.221.18.66"),
    ("A5", "Wired > Tachibana", 2, 4, "/30", "255.255.255.252", "192.221.23.40", "192.221.23.43", "192.221.23.41 - 192.221.23.42"),
    ("A6", "Psyche > Switch3 > Karl, Lin", 881, 1024, "/22", "255.255.252.0", "192.221.0.0", "192.221.3.255", "192.221.0.1 - 192.221.3.254"),
    ("A7", "Copland > Juri", 32, 64, "/26", "255.255.255.192", "192.221.10.0", "192.221.10.63", "192.221.10.1 - 192.221.10.62"),
    ("A8", "Copland > Switch4 > Masayuki", 301, 512, "/23", "255.255.254.0", "192.221.8.0", "192.221.9.255", "192.221.8.1 - 192.221.9.254"),
    ("A9", "Schumann > Akashic", 4, 8, "/29", "255.255.255.248", "192.221.10.72", "192.221.10.79", "192.221.10.73 - 192.221.10.78"),
    ("A10", "Schumann > Accela", 2, 4, "/30", "255.255.255.252", "192.221.10.80", "192.221.10.83", "192.221.10.81 - 192.221.10.82"),
    ("A11", "Accela > Switch5 > Omnipresence, Denpa", 514, 1024, "/22", "255.255.252.0", "192.221.4.0", "192.221.7.255", "192.221.4.1 - 192.221.7.254"),
    ("A12", "Navi > Switch6 > Alice, Reika", 254, 256, "/24", "255.255.255.0", "192.221.16.0", "192.221.16.255", "192.221.16.1 - 192.221.16.254"),
    ("A13", "Navi > Switch7 > Taro", 58, 64, "/26", "255.255.255.192", "192.221.18.0", "192.221.18.63", "192.221.18.1 - 192.221.18.62"),
    ("A14", "Navi > Switch8 > Yasuo, Miho, Kuma", 143, 256, "/24", "255.255.255.0", "192.221.17.0", "192.221.17.255", "192.221.17.1 - 192.221.17.254"),
    ("A15", "Tachibana > Switch9 > Collective, Ghost", 267, 512, "/23", "255.255.254.0", "192.221.20.0", "192.221.21.255", "192.221.20.1 - 192.221.21.254"),
    ("A16", "Tachibana > Deus", 2, 4, "/30", "255.255.255.252", "192.221.23.44", "192.221.23.47", "192.221.23.45 - 192.221.23.46"),
    ("A17", "Deus > Switch10 > Lilith, Specter", 99, 128, "/25", "255.255.255.128", "192.221.22.0", "192.221.22.127", "192.221.22.1 - 192.221.22.126"),
    ("A18", "Deus > Protocol7", 2, 4, "/30", "255.255.255.252", "192.221.23.48", "192.221.23.51", "192.221.23.49 - 192.221.23.50"),
    ("A19", "Protocol7 > Switch11 > Chisa, Hodgeson", 33, 64, "/26", "255.255.255.192", "192.221.22.128", "192.221.22.191", "192.221.22.129 - 192.221.22.190"),
    ("A20", "Protocol7 > Knights", 2, 4, "/30", "255.255.255.252", "192.221.23.52", "192.221.23.55", "192.221.23.53 - 192.221.23.54"),
    ("A21", "Knights > Eiri", 3, 8, "/29", "255.255.255.248", "192.221.23.32", "192.221.23.39", "192.221.23.33 - 192.221.23.38"),
    ("A22", "Knights > Phantoma", 2, 4, "/30", "255.255.255.252", "192.221.23.56", "192.221.23.59", "192.221.23.57 - 192.221.23.58"),
    ("A23", "Phantoma > Switch12 > Semi", 15, 32, "/27", "255.255.255.224", "192.221.23.0", "192.221.23.31", "192.221.23.1 - 192.221.23.30"),
    ("A24", "Phantoma > Shibuya", 2, 4, "/30", "255.255.255.252", "192.221.23.60", "192.221.23.63", "192.221.23.61 - 192.221.23.62"),
    ("A25", "Shibuya > Switch13 > Lain, Mika", 62, 64, "/26", "255.255.255.192", "192.221.22.192", "192.221.22.255", "192.221.22.193 - 192.221.22.254")
]

TREE_DATA = [
    ("Tahap I", [
        ("B1", "A6 (/22)", "A11 (/22)", "1024 + 1024 = 2048", "/21"),
        ("B2", "A8 (/23)", "A7 (/26)", "512 + 64 = 576 -> muat di 1024", "/22"),
        ("B3", "A3 (/29)", "A9 (/29)", "8 + 8 = 16", "/28"),
        ("B4", "A10 (/30)", "-", "4 + 0 = 4", "/30"),
        ("B5", "A12 (/24)", "A14 (/24)", "256 + 256 = 512", "/23"),
        ("B6", "A13 (/26)", "A4 (/30)", "64 + 4 = 68 -> muat di 128", "/25"),
        ("B7", "A15 (/23)", "A17 (/25)", "512 + 128 = 640 -> muat di 1024", "/22"),
        ("B8", "A19 (/26)", "A25 (/26)", "64 + 64 = 128", "/25"),
        ("B9", "A23 (/27)", "A21 (/29)", "32 + 8 = 40 -> muat di 64", "/26"),
        ("B10", "A5 (/30)", "A16 (/30)", "4 + 4 = 8", "/29"),
        ("B11", "A18 (/30)", "A20 (/30)", "4 + 4 = 8", "/29"),
        ("B12", "A22 (/30)", "A24 (/30)", "4 + 4 = 8", "/29"),
        ("B13", "A1 (/25)", "A2 (/30)", "128 + 4 = 132 -> muat di 256", "/24")
    ]),
    ("Tahap II", [
        ("C1", "B1 (/21)", "B2 (/22)", "2048 + 1024 = 3072 -> muat di 4096", "/20"),
        ("C2", "B5 (/23)", "B6 (/25)", "512 + 128 = 640 -> muat di 1024", "/22"),
        ("C3", "B7 (/22)", "B8 (/25)", "1024 + 128 = 1152 -> muat di 2048", "/21"),
        ("C4", "B9 (/26)", "B10 (/29)", "64 + 8 = 72 -> muat di 128", "/25"),
        ("C5", "B13 (/24)", "-", "256 + 0 = 256", "/24")
    ]),
    ("Tahap III", [
        ("D1", "C1 (/20)", "-", "4096", "/20"),
        ("D2", "C3 (/21)", "C4 (/25)", "2048 + 128 = 2176 -> muat di 4096", "/20"),
        ("D3", "C2 (/22)", "C5 (/24)", "1024 + 256 = 1280 -> muat di 2048", "/21")
    ]),
    ("Tahap IV", [
        ("E1", "D1 (/20)", "-", "4096", "/20"),
        ("E2", "D2 (/20)", "D3 (/21)", "4096 + 2048 = 6144 -> muat di 8192 (supernet)", "/20")
    ]),
    ("Tahap V (Root)", [
        ("F1", "E1 (/20)", "E2 (/20)", "4096 + 4096 = 8192", "/19")
    ])
]

def print_header():
    print("=" * 80)
    print("   PROGRAM BANTU DEMO PRAKTIKUM MODUL 4 - KELOMPOK K-20 (192.221.0.0/19)")
    print("=" * 80)

def show_rumus():
    print("\n[1] CARA MENGHITUNG KEBUTUHAN HOST & PENENTUAN PREFIX")
    print("-" * 80)
    print("Rumus Modul 4 Poin 8:")
    print("  Kebutuhan Subnet = Jumlah Host Riil + Jumlah Interface Router pada Subnet Tersebut")
    print("  Total IP Ditampung = Kebutuhan Subnet + 2 (untuk Network ID dan Broadcast)")
    print("  Cari pangkat 2 terkecil: 2^n >= Total IP Ditampung")
    print("  Prefix CIDR = 32 - n")
    print("-" * 80)
    print(f"{'Subnet':<6} | {'Jalur Topologi':<38} | {'Host+R':<7} | {'+2':<5} | {'2^n':<6} | {'Prefix'}")
    print("-" * 80)
    for s, route, h, cap, p, mask, net, bc, rng in SUBNETS:
        print(f"{s:<6} | {route:<38} | {h:<7} | {h+2:<5} | {cap:<6} | {p}")
    print("-" * 80)
    print("Total Host Riil + Router = 2814 Host. Butuh (+2) = 2816 IP.")
    print("Pangkat terdekat: 2^13 = 8192 IP -> Prefix Root = 32 - 13 = /19 (192.221.0.0/19)")

def show_tree():
    print("\n[2] CARA PERHITUNGAN POHON PENGGABUNGAN CIDR (BOTTOM-UP)")
    print("-" * 80)
    print("Pohon CIDR dibangun dari bawah (daun A1..A25) menuju ke atas (akar F1 /19).")
    print("Logika penggabungan:")
    print("  1. Subnet bertetangga dijumlahkan kapasitasnya.")
    print("  2. Cari pangkat 2 terdekat yang bisa menampung total kapasitas tersebut.")
    print("-" * 80)
    for stage_name, items in TREE_DATA:
        print(f"\n🔹 {stage_name}:")
        for target, s1, s2, calc, final_p in items:
            print(f"   {target:<4} = {s1:<12} + {s2:<12} | Hitungan: {calc:<38} -> {final_p}")

def show_allocation():
    print("\n[3] CARA SUBNETTING ALOKASI IP ADDRESS (TOP-DOWN)")
    print("-" * 90)
    print("Dari Root 192.221.0.0/19 dipecah menjadi 2 cabang utama /20:")
    print("  - Cabang Kiri (E1) : 192.221.0.0/20   (192.221.0.0   - 192.221.15.255) -> Sayap Kiri")
    print("  - Cabang Kanan (E2): 192.221.16.0/20  (192.221.16.0  - 192.221.31.255) -> Sayap Tengah & Kanan")
    print("-" * 90)
    print(f"{'Subnet':<5} | {'Prefix':<5} | {'Network ID':<15} | {'Netmask':<16} | {'Broadcast':<15} | {'Range Usable IP'}")
    print("-" * 90)
    for s, route, h, cap, p, mask, net, bc, rng in SUBNETS:
        print(f"{s:<5} | {p:<5} | {net:<15} | {mask:<16} | {bc:<15} | {rng}")

def find_subnet(name):
    name = name.strip().upper()
    for s, route, h, cap, p, mask, net, bc, rng in SUBNETS:
        if s == name:
            print(f"\n[DETAIL SUBNET {s}]")
            print(f"- Jalur Topologi  : {route}")
            print(f"- Host Riil + Rtr : {h} Host")
            print(f"- Total Butuh (+2): {h+2} IP")
            print(f"- Alokasi Blok 2^n: {cap} IP (Prefix {p})")
            print(f"- Subnet Mask     : {mask}")
            print(f"- Network ID      : {net}")
            print(f"- Broadcast ID    : {bc}")
            print(f"- Range Usable IP : {rng}")
            return
    print(f"Subnet '{name}' tidak ditemukan! Masukkan nama seperti A1, A6, A15, dll.")

def main():
    print_header()
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "rumus": show_rumus()
        elif cmd == "tree": show_tree()
        elif cmd == "alokasi": show_allocation()
        elif cmd.startswith("a"): find_subnet(cmd)
        else: print("Argumen tidak dikenali: rumus, tree, alokasi, [A1-A25]")
        return

    while True:
        print("\nPilih Menu:")
        print("1. Cara Menghitung Kebutuhan IP & Prefix A1-A25")
        print("2. Pohon Penggabungan CIDR (Bottom-Up: Tahap I - V)")
        print("3. Tabel Alokasi IP CIDR (Top-Down Subnetting)")
        print("4. Cari Detail Subnet Tertentu (misal: A6, A11, A25)")
        print("5. Keluar")
        pilihan = input("Masukkan pilihan (1-5): ").strip()
        if pilihan == "1": show_rumus()
        elif pilihan == "2": show_tree()
        elif pilihan == "3": show_allocation()
        elif pilihan == "4":
            sub = input("Masukkan nama subnet (A1 - A25): ").strip()
            find_subnet(sub)
        elif pilihan == "5":
            print("Selesai. Sukses demonya!")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
