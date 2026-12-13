"""Review sheets: every word's picture next to its filled-in sentence, so a mismatch (a boy picture with 'The tiger is angry',
a food stall with 'We eat lunch in the canteen') is caught by eye before publishing.   py src/check_pairs.py [sm1|bm1]
Writes src/art/preview/pairs_<set>_<n>.jpg (24 pairs per sheet)."""
import json, os, sys, io, base64, textwrap
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__))
imgs = json.load(open(os.path.join(here, 'imgs.json')))
font = lambda n: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', n)
for key, fn in (('sm1', 'words.json'), ('bm1', 'words_bm1.json')):
    if len(sys.argv) > 1 and sys.argv[1] != key: continue
    words = json.load(open(os.path.join(here, fn), encoding='utf8'))
    out = os.path.join(here, 'art', 'preview'); os.makedirs(out, exist_ok=True)
    per, cols, cw, ch = 24, 4, 440, 190
    for n in range(0, len(words), per):
        chunk = words[n:n + per]; rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * cw, rows * ch), 'white'); d = ImageDraw.Draw(sheet)
        for i, w in enumerate(chunk):
            x, y = (i % cols) * cw, (i // cols) * ch
            d.rectangle([x + 2, y + 2, x + cw - 3, y + ch - 3], outline=(200, 205, 225))
            p = w.get('p')
            if p and p[0] == '@' and p[1:] in imgs:
                im = Image.open(io.BytesIO(base64.b64decode(imgs[p[1:]].split(',')[1]))).convert('RGBA').resize((150, 150))
                sheet.paste(im, (x + 8, y + 30), im)
            elif p and p[0] == '#': d.rectangle([x + 20, y + 40, x + 130, y + 150], fill=p)
            else: d.text((x + 30, y + 90), 'no picture', fill=(150, 150, 150), font=font(16))
            d.text((x + 8, y + 6), w['w'], fill=(20, 30, 90), font=font(20))
            s = w['s'].replace('___', w['w'].upper())
            d.multiline_text((x + 166, y + 40), '\n'.join(textwrap.wrap(s, 22)), fill=(20, 20, 20), font=font(20), spacing=6)
        sheet.save(os.path.join(out, f'pairs_{key}_{n // per + 1}.jpg'), quality=85)
    print(key, (len(words) + per - 1) // per, 'sheets')
