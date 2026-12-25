#!/bin/sh
# Runs every check there is outside the game. Usage: tests/run.sh <HellForge>. ZIG: the zig command (HellForge pins 0.17.0).
set -e
cd "$(dirname "$0")/.."
sdk="$1/native/mod-sdk"
out=$(mktemp -d)
mkdir "$out/save"
for s in ships/*; do python3 tools/ship.py check "$s"; done
python3 tools/gear.py "$1" gear/*
python3 tests/gear_test.py "$1"
python3 tools/gear_tables.py "$1" siegeworks/src/tables.inc
dll() { # folder, name, libraries
    $ZIG cc -std=c11 -target x86_64-windows-gnu -shared -O2 -Wall -Werror -Wno-unused-parameter -s -I "$sdk" -o "$1/$2.dll" "$1"/src/*.c $3
    rm -f "$1"/*.lib "$1"/*.pdb
}
dll shipyard shipyard
dll siegeworks siegeworks -luser32
echo "dlls ok"
CATALOGUE="$1/data/catalogue-default" dotnet run --project tests/hellforge_check -c Release -p:HellForge="$1" -- shipyard siegeworks gear/* ships/* > "$out/hf" || { tail -5 "$out/hf"; exit 1; }
cat "$out/hf"
strict="-g -fsanitize=address,undefined -Wall -Wextra -Wno-unused-parameter -Wno-missing-field-initializers -Werror"
gcc $strict -Ishipyard/src -I"$sdk" '-D__declspec(x)=' tests/host_test.c shipyard/src/*.c -lm -o "$out/host"
LOCALAPPDATA="$out/save" ASAN_OPTIONS=detect_leaks=0 "$out/host" ships/flagship ships/drill-hall "$(awk '$1=="price-medals"{print $2}' "$out/hf")" "$(awk '$1=="price-super-samples"{print $2}' "$out/hf")"
gcc $strict -Isiegeworks/src -I"$sdk" '-D__declspec(x)=' tests/works_test.c siegeworks/src/*.c -lm -o "$out/works"
LOCALAPPDATA="$out/save" ASAN_OPTIONS=detect_leaks=0 "$out/works" gear/super-heavy gear/siege-burner
rm -r "$out"
