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
