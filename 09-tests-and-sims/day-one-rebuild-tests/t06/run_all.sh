#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
(cd 023-tiny-ba-seed && python3 validate.py > /dev/null && python3 test_seed.py > /dev/null && python3 test_seed_extra.py > /dev/null)
(cd 126-fuel-and-power-mixes && python3 test_fuel.py > /dev/null && python3 test_vehicle.py > /dev/null)
(cd 112-interlocking-layers && python3 test_interlock.py > /dev/null && python3 post.py > /dev/null)
(cd common && python3 screen.py > /dev/null)
echo rerun done
