#!/bin/sh
# Rebuild the faceted weapons, add them to the manifest, and make the proof sheet and the phone pictures.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
IDS=""
for f in item*.py; do python3 "$f" | tail -1; done
python3 make_manifest.py
