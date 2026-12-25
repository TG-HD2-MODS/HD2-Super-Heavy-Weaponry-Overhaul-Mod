#!/bin/sh
# Runs both frameworks' checks with the ships and gear in this repo. Usage: tests/run.sh <HellForge> <Shipyard clone> <Siegeworks clone>. ZIG: the zig command (HellForge pins 0.17.0).
set -e
here=$(cd "$(dirname "$0")/.." && pwd)
sh "$2/tests/run.sh" "$1" "$here"
sh "$3/tests/run.sh" "$1" "$here"
