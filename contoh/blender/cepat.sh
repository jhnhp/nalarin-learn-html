#!/bin/bash
# cepat.sh <lebar> <tinggi> <sampel> <serempak> adegan...   (pratinjau beberapa adegan bersamaan)
D="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; mkdir -p "$D/keluaran"; W=$1; H=$2; S=$3; N=$4; shift 4
printf '%s\n' "$@" | xargs -P "$N" -I{} bash -c "blender -b --factory-startup -P '$D/jalan.py' -- {} $W $H $S '$D/keluaran/{}.png' > '$D/keluaran/{}.log' 2>&1; grep -E '#RENDER|Error|error:|Traceback|line [0-9]+, in' '$D/keluaran/{}.log' | sed 's/^/{}: /' | tail -6"
