#!/bin/sh
# Rebuild the buildings (the old stone house, about 40 seconds; the broken watchtower, about 3 minutes; the castle
# gatehouse, about 5 minutes; the herders' round tent, about 6 minutes; the fortune tent, about 15 minutes), the manifest, each building's proof sheet and
# the phone viewers (ruins and tents), then walk through each building in its viewer at phone size (each walk must end
# with WALK CHECK PASSED).
# One building only:  sh run_all.sh u3   (the house)   or   sh run_all.sh u1   (the tower)   or   sh run_all.sh u4
# (the gatehouse)   or   sh run_all.sh n3   (the round tent)   or   sh run_all.sh n2   (the fortune tent)
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
M=../../collections/altar-pieces-and-places/models
W=${1:-all}
if [ "$W" = all ] || [ "$W" = u3 ]; then python3 u3_old_stone_house.py | grep -E "SCULPT|seconds"; fi
if [ "$W" = all ] || [ "$W" = u1 ]; then python3 u1_broken_watchtower.py | grep -E "SCULPT|seconds"; fi
if [ "$W" = all ] || [ "$W" = u4 ]; then python3 u4_castle_gatehouse.py | grep -E "SCULPT|seconds|GLB"; fi
if [ "$W" = all ] || [ "$W" = n3 ]; then python3 n3_herders_round_tent.py | grep -E "SCULPT|seconds|GLB"; fi
if [ "$W" = all ] || [ "$W" = n2 ]; then python3 n2_fortune_tent.py | grep -E "SCULPT|seconds|GLB"; fi
python3 make_manifest.py
if [ "$W" = all ] || [ "$W" = u3 ]; then python3 -I make_sheet.py $M/models-sheet.jpg u3-the-old-stone-house; fi
if [ "$W" = all ] || [ "$W" = u1 ]; then python3 -I make_sheet.py $M/u1-the-broken-watchtower-sheet.jpg u1-the-broken-watchtower; fi
if [ "$W" = all ] || [ "$W" = u4 ]; then python3 -I make_sheet.py $M/u4-the-castle-gatehouse-sheet.jpg u4-the-castle-gatehouse; fi
if [ "$W" = all ] || [ "$W" = n3 ]; then python3 -I make_sheet.py $M/n3-the-herders-round-tent-sheet.jpg n3-the-herders-round-tent; fi
if [ "$W" = all ] || [ "$W" = n2 ]; then python3 -I make_sheet.py $M/n2-the-fortune-tent-sheet.jpg n2-the-fortune-tent; fi
python3 build_viewer.py $M/ruins-viewer.html group:ruins
# the tents have their own page
python3 build_viewer.py $M/tents-viewer.html group:tents
mkdir -p /home/claude/work/ruins01
if [ "$W" = all ] || [ "$W" = u3 ]; then python3 -I shoot_viewer.py $M/ruins-viewer.html /home/claude/work/ruins01/viewer u3-the-old-stone-house; fi
if [ "$W" = all ] || [ "$W" = u1 ]; then python3 -I shoot_viewer.py $M/ruins-viewer.html /home/claude/work/ruins01/viewer-u1 u1-the-broken-watchtower; fi
if [ "$W" = all ] || [ "$W" = u4 ]; then python3 -I shoot_viewer.py $M/ruins-viewer.html /home/claude/work/ruins01/viewer-u4 u4-the-castle-gatehouse; fi
if [ "$W" = all ] || [ "$W" = n3 ]; then python3 -I shoot_viewer.py $M/tents-viewer.html /home/claude/work/ruins01/viewer-n3 n3-the-herders-round-tent; fi
if [ "$W" = all ] || [ "$W" = n2 ]; then python3 -I shoot_viewer.py $M/tents-viewer.html /home/claude/work/ruins01/viewer-n2 n2-the-fortune-tent; fi
