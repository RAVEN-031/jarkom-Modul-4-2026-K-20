#!/bin/sh
ip addr add 192.221.24.3/25 dev eth0
ip link set dev eth0 up
ip route add default via 192.221.24.1
