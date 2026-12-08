#!/bin/sh
# Rebuild the four models, add them to the manifest, and make the proof sheet and the phone pictures.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
IDS="18-the-heron-queens-spear m7-the-witching-hour p1-plain-bearded-axe r19-the-gnarled-oak-staff"
python3 item18_heron_queens_spear.py | tail -1
python3 itemM7_witching_hour.py | tail -1
python3 itemP1_plain_bearded_axe.py | tail -1
python3 itemR19_gnarled_oak_staff.py | tail -1
python3 make_manifest.py
python3 -I make_sheet.py ../../collections/fantasy-weapons/models/models-sheet-2.jpg $IDS
python3 -I phone_picture.py $IDS
