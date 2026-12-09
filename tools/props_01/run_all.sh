#!/bin/sh
# Rebuild the three lanterns, the manifest, the proof sheet and the objects page.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
IDS="u1-p3-signal-lantern u5-p3-foxfire-lantern n1-p3-faire-lantern"
OUT=../../collections/altar-pieces-and-places/models/props
python3 -B itemU1p3_signal_lantern.py | tail -1
python3 -B itemU5p3_foxfire_lantern.py | tail -1
python3 -B itemN1p3_faire_lantern.py | tail -1
python3 -B make_manifest.py
python3 -I -B make_sheet.py $OUT/models-sheet.jpg $IDS
python3 -I -B phone_picture.py $IDS
PICKS=""; for i in $IDS; do PICKS="$PICKS altar-pieces-and-places/props:$i"; done
python3 -I -B ../effects/build_objects_viewer.py $OUT/objects-viewer.html $PICKS
rm -rf __pycache__
