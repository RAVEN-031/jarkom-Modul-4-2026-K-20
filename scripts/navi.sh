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
