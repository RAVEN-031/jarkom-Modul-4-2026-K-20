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
