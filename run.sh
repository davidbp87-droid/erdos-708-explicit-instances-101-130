#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 generate.py
nice -n 10 python3 verify.py
nice -n 10 python3 verify2.py
