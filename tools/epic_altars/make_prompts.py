import json, base64, io, html, sys
from PIL import Image
EA = '/home/claude/chriskizer91-ops/io-and-kore-lighting-the-alters-/'
plan = json.load(open('/mnt/project-files/epic-altars/plan/altars.json'))
refs = [
 (EA+'docs/altars/walk/28_great_dressed.jpg', 'Game: the great altar, dressed and lit (Eleven Altars)'),
 (EA+'docs/altars/look/great_night_close.jpg', 'Game: the great altar at night, close'),
 (EA+'docs/altars/look/lesser_night_close.jpg', 'Game: the lesser altar (save and rest stone)'),
 (EA+'docs/reference/art/observatory-great-star-floor.png', 'Your lore art: the great star floor'),
 (EA+'docs/reference/art/kore-thread-table.png', 'Your lore art: Kore\'s thread table'),
 (EA+'docs/reference/art/wayside-altar-star-stone.png', 'Your lore art: the wayside star stone'),
]
def b64(p, w=900):
    im = Image.open(p).convert('RGB'); r = w / im.width
    if r < 1: im = im.resize((w, int(im.height * r)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=78); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
STYLE = ("Match the look of the attached reference images: painted fantasy art of the world of Thareia, a night palette of "
 "violet, plum and indigo, wet worn stone, a gold ten-pointed star inside a ten-sided outline as the sacred sign, drip candles, "
 "Kore's red and gold threads with little brass bells, soft glowing light and rich detail. No people, no animals, no text, no watermark.")
def prompts(a):
    n = a['name']
    return [
     ('1-scene', 'The altar at night (most useful)', f"{n}, a sacred altar in {a['land']}, in the world of Thareia. {a['form']} On and around it: {a['things']}. Stone: {a['stone']}. Lighting: {a['light']}. Mood: {a['mood'].lower()}. Three-quarter view from a little above, the whole altar in frame with some ground and plants around it. {STYLE} Wide 3:2 picture."),
     ('2-views', 'Views for building the 3D model (most useful)', f"A modeling reference sheet of {n}: {a['form']} Show the altar alone in four views on one plain mid-grey background: front, right side, back, and straight down from the top. Flat, even studio light, no cast shadows, no perspective (orthographic), the same size in every view, lined up in a row. Show the stone shapes, the carving and the {a['stone']} clearly. Only the stone structure and anything built into it, no loose objects, no ground, no plants. Painted in the same style and colours as the attached references. No text, no labels. Wide 3:2 picture."),
     ('3-things', 'The things on the altar', f"An object sheet of the things set on {n}: {a['things']}. Each object on its own, spaced out in a neat grid on one plain mid-grey background, seen from the front and a little above, flat even studio light, no cast shadows. Painted in the same style and colours as the attached references, rich detail. No text, no labels. Square picture."),
     ('4-stone', 'Stone texture (seamless)', f"A seamless, tileable square texture of the stone of {n}: {a['stone']}, worn and weathered, with a few fine cracks, chipped edges of joints and a thin line of the inlay running across it. Seen straight on, perfectly flat, even light with no shadows or highlights, no perspective. It must tile without seams on all four sides. Square picture."),
    ]
cards = []
for a in plan:
    ps = ''.join(f'''<div class="p"><div class="ph"><b>{a['id']}-{k}</b> · {html.escape(t)}</div>
<textarea readonly rows="6">{html.escape(txt)}</textarea>
<button onclick="cp(this)">Copy prompt</button><span class="save">Save the result as <code>{a['id']}-{k}.png</code></span></div>''' for k, t, txt in prompts(a))
    cards.append(f'''<section><h2>{a['id']} · {html.escape(a['name'])}</h2>
<div class="tag">{html.escape(a['land'])} · {html.escape(a['mood'])}</div>
<p class="desc">{html.escape(a['form'])}</p>{ps}</section>''')
refimgs = ''.join(f'<figure><img src="{b64(p)}"><figcaption>{html.escape(c)}</figcaption></figure>' for p, c in refs)
page = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ten Epic Altars · picture prompts</title><style>
body{{margin:0;background:#17141f;color:#ece6f4;font:16px/1.45 system-ui,sans-serif}} main{{max-width:860px;margin:auto;padding:18px}}
h1{{font:600 26px Georgia,serif;color:#f0d79a;margin:.2em 0}} h2{{font:600 21px Georgia,serif;color:#f0d79a;margin:0}}
section{{background:#221d2e;border-radius:14px;padding:16px;margin:18px 0}} .tag{{color:#b9a8d8;font-size:14px;margin:2px 0 8px}}
.desc{{color:#d8cfe6;margin:0 0 10px}} .p{{border-top:1px solid #3a3150;padding:10px 0}} .ph{{margin-bottom:6px}}
textarea{{width:100%;box-sizing:border-box;background:#120f18;color:#ece6f4;border:1px solid #3a3150;border-radius:8px;padding:8px;font:14px/1.4 system-ui}}
button{{background:#c9a24e;color:#1a1420;border:0;border-radius:8px;padding:8px 14px;font-weight:600;margin:6px 8px 0 0}}
.save{{font-size:13px;color:#b9a8d8}} code{{color:#f0d79a}}
.refs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}} figure{{margin:0}} img{{width:100%;border-radius:8px}}
figcaption{{font-size:13px;color:#b9a8d8}} ol li{{margin:4px 0}}</style></head><body><main>
<h1>Ten Epic Altars · picture prompts</h1>
<p>Forty prompts for ChatGPT Images, four for each altar. The <b>scene</b> and <b>views</b> pictures help the most; the others make the texture pack and the small things on each altar.</p>
<ol><li>Save the six reference pictures below (press and hold, then Save image).</li>
<li>In ChatGPT, attach the reference pictures, paste one prompt, and send.</li>
<li>Save each result with the name shown under its prompt, then send the pictures back to me in our chat.</li></ol>
<p>I'm already building from your game's look, so you can send them in any order, a few at a time.</p>
<h2>Reference pictures to attach</h2><div class="refs">{refimgs}</div>
{''.join(cards)}
</main><script>function cp(b){{const t=b.parentNode.querySelector('textarea');t.select();navigator.clipboard?navigator.clipboard.writeText(t.value):document.execCommand('copy');b.textContent='Copied';setTimeout(()=>b.textContent='Copy prompt',1500)}}</script></body></html>'''
open(sys.argv[1], 'w').write(page); print(len(page)//1024, 'KB')
