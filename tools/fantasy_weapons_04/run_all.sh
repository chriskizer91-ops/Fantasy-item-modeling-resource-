#!/bin/sh
# Rebuild the nine knives, add them to the manifest, and make the two proof sheets and the phone pictures.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
IDS="01-faire-cutlers-knife 04-owl-hush-knife p4-plain-lantern-hanger p5-plain-jester-rondel r3-the-bladesmiths-messer r4-the-broken-back-seax r5-the-ironwood-camp-knife r6-the-mountain-kukri r10-the-shell-guard-main-gauche"
python3 item01_faire_cutlers_knife.py | tail -1
python3 item04_owl_hush_knife.py | tail -1
python3 itemP4_plain_lantern_hanger.py | tail -1
python3 itemR4_broken_back_seax.py | tail -1
python3 itemR5_ironwood_camp_knife.py | tail -1
python3 itemR6_mountain_kukri.py | tail -1
python3 itemP5_plain_jester_rondel.py | tail -1
python3 itemR3_bladesmiths_messer.py | tail -1
python3 itemR10_shell_guard_main_gauche.py | tail -1
python3 make_manifest.py
# two sheets: nine knives on one is taller than a picture reader takes (make_sheet stops at 7,900 pixels)
python3 -I make_sheet.py ../../collections/fantasy-weapons/models/models-sheet-4.jpg 01-faire-cutlers-knife 04-owl-hush-knife p4-plain-lantern-hanger r4-the-broken-back-seax r5-the-ironwood-camp-knife r6-the-mountain-kukri
python3 -I make_sheet.py ../../collections/fantasy-weapons/models/models-sheet-4b.jpg p5-plain-jester-rondel r3-the-bladesmiths-messer r10-the-shell-guard-main-gauche
python3 -I phone_picture.py $IDS
