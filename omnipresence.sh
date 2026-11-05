#!/bin/sh
ip addr add 192.221.4.2/22 dev eth0
ip link set dev eth0 up
ip route add default via 192.221.4.1
