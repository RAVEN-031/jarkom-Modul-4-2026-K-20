#!/bin/sh
echo "=== PING TEST DARI NODE INI ==="
echo "Testing Gateway Lokal..."
ip route | grep default

echo "Testing Ping ke Gateway..."
gw=$(ip route | grep default | awk '{print $3}')
ping -c 2 $gw

echo "Testing Ping ke Cyberia (JJ)..."
ping -c 2 192.221.24.3

echo "Testing Ping ke Internet (DNS Google)..."
ping -c 2 8.8.8.8
