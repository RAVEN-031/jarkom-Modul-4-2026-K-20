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
