#!/bin/sh
# Runs every check there is outside the game. Usage: tests/run.sh <HellForge>. ZIG: the zig command (HellForge pins 0.17.0).
set -e
cd "$(dirname "$0")/.."
sdk="$1/native/mod-sdk"
out=$(mktemp -d)
mkdir "$out/save"
for s in ships/*; do python3 tools/ship.py check "$s"; done
CATALOGUE="$1/data/catalogue-default" dotnet run --project tests/hellforge_check -c Release -p:HellForge="$1" -- shipyard ships/* > "$out/hf" || { tail -5 "$out/hf"; exit 1; }
cat "$out/hf"
gcc -g -fsanitize=address,undefined -Wall -Wextra -Wno-unused-parameter -Wno-missing-field-initializers -Werror -Ishipyard/src -I"$sdk" '-D__declspec(x)=' tests/host_test.c shipyard/src/*.c -lm -o "$out/host"
LOCALAPPDATA="$out/save" ASAN_OPTIONS=detect_leaks=0 "$out/host" ships/flagship ships/drill-hall "$(awk '$1=="price-medals"{print $2}' "$out/hf")" "$(awk '$1=="price-super-samples"{print $2}' "$out/hf")"
$ZIG cc -std=c11 -target x86_64-windows-gnu -shared -O2 -Wall -Werror -Wno-unused-parameter -s -I "$sdk" -o shipyard/shipyard.dll shipyard/src/*.c
rm -f shipyard/*.lib shipyard/*.pdb
echo "dll ok"
rm -r "$out"
