#!/bin/sh
# Rebuild both models (about 20 seconds each), the manifest, the proof sheet and the phone pictures.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 itemR1_highland_claymore.py | tail -1
python3 item02_peat_cutters_hook_knife.py | tail -1
python3 make_manifest.py
python3 -I make_sheet.py ../../collections/fantasy-weapons/models/models-sheet.jpg r1-the-highland-claymore 02-peat-cutters-hook-knife
python3 -I phone_picture.py
