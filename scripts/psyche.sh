#!/bin/sh
sysctl -w net.ipv4.ip_forward=1
ip addr add 192.221.10.66/29 dev eth0
ip link set dev eth0 up
ip addr add 192.221.0.1/22 dev eth1
ip link set dev eth1 up
ip route add default via 192.221.10.65
