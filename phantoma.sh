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
