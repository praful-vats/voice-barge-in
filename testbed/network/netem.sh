#!/bin/sh
# Invoke only inside a dedicated --network none container with NET_ADMIN.
set -eu
test -f /.dockerenv || { echo "Requires a disposable test container"; exit 2; }
test "$(ls /sys/class/net)" = lo || { echo "Expected loopback-only container"; exit 2; }
tc qdisc add dev lo root handle 1: netem delay 35ms 8ms loss 1%
trap 'tc qdisc del dev lo root handle 1:' EXIT
tc -s qdisc show dev lo
"$@"
tc -s qdisc show dev lo
