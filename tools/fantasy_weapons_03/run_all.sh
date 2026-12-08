#!/bin/sh
# Rebuild the two described models, add them to the manifest, and make the proof sheet and the phone pictures.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
IDS="d1-the-comet-tail-falchion d2-the-bell-ringers-war-hammer"
python3 itemD1_comet_tail_falchion.py | tail -1
python3 itemD2_bell_ringers_war_hammer.py | tail -1
python3 make_manifest.py
python3 -I make_sheet.py ../../collections/fantasy-weapons/models/models-sheet-3.jpg $IDS
python3 -I phone_picture.py $IDS
