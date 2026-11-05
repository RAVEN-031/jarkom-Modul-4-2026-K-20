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
