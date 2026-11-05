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
