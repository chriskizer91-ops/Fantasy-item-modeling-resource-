#!/bin/sh
# Rebuild the four faceted weapons, add them to the manifest, and make the proof sheet and the phone pictures.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
IDS="x4-the-starfold-greatsword x7-the-cosmic-voidhammer x11-the-crimson-cleaver x13-the-crescent-moon-sickle"
python3 itemX4_starfold_greatsword.py | tail -1
python3 itemX7_cosmic_voidhammer.py | tail -1
python3 itemX11_crimson_cleaver.py | tail -1
python3 itemX13_crescent_moon_sickle.py | tail -1
python3 make_manifest.py
python3 -I make_sheet.py ../../collections/fantasy-weapons/models/models-sheet-5.jpg $IDS
python3 -I phone_picture.py $IDS
rm -rf __pycache__
