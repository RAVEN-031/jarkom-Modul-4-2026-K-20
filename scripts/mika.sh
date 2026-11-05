#!/bin/sh
ip addr add 192.221.22.195/26 dev eth0
ip link set dev eth0 up
ip route add default via 192.221.22.193
