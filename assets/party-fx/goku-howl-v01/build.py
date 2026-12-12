"""Deterministic cleanup, registration, packing and metadata for Goku Howl v01."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib, io, json, zipfile, xml.etree.ElementTree as ET
import numpy as np

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST

def source_cells(name, threshold):
    raw = np.array(Image.open(P / 'source' / name).convert('RGBA'))
    cells = []
    for i in range(8):
        cell = raw[(i//4)*512:(i//4+1)*512, (i%4)*384:(i%4+1)*384].copy()
        cell[:, :, 3] = np.where(cell[:, :, 3] >= threshold, 255, 0)
        cell[cell[:, :, 3] == 0] = 0
        cells.append(Image.fromarray(cell))
    return cells

def palette_map(cells, colours):
    pixels = np.concatenate([np.array(im).reshape(-1, 4) for im in cells])
    rgb = pixels[pixels[:, 3] > 0, :3]
    pal = Image.fromarray(rgb.reshape(1, -1, 3)).quantize(colors=colours, method=Image.Quantize.MEDIANCUT)
    palette = pal.getpalette()[:colours*3]
    out = []
    for im in cells:
        mapped = im.convert('RGB').quantize(palette=pal, dither=Image.Dither.NONE).convert('RGBA')
        mapped.putalpha(im.getchannel('A'))
        a = np.array(mapped); a[a[:, :, 3] == 0] = 0
        out.append(Image.fromarray(a))
    return out, ['#%02X%02X%02X' % tuple(palette[i:i+3]) for i in range(0, len(palette), 3)]

def pack(cells, n):
    sheet = Image.new('RGBA', (n*4, n*2))
    for i, cell in enumerate(cells):
        sheet.alpha_composite(cell, ((i%4)*n, (i//4)*n))
    return sheet

def write_ora(name, image):
    a = np.array(image); lum = a[:, :, :3].mean(2)
    root = ET.Element('image', w=str(image.width), h=str(image.height), name=name)
    stack = ET.SubElement(root, 'stack'); layers = []
    for label, mask in [('Highlights', lum >= 130), ('Midtones', (lum >= 48) & (lum < 130)), ('Ink and shadow', lum < 48)]:
        b = a.copy(); b[~mask] = 0; layer = Image.fromarray(b); layers.append(layer)
        ET.SubElement(stack, 'layer', name=label, src=f'data/layer{len(layers)}.png', opacity='1.0', visibility='visible', x='0', y='0', **{'composite-op':'svg:src-over'})
    with zipfile.ZipFile(P / name, 'w') as z:
        z.writestr('mimetype', 'image/openraster', compress_type=zipfile.ZIP_STORED)
        z.writestr('stack.xml', ET.tostring(root))
        for i, layer in enumerate(layers):
            b = io.BytesIO(); layer.save(b, format='PNG'); z.writestr(f'data/layer{i+1}.png', b.getvalue())
        b = io.BytesIO(); image.save(b, format='PNG'); z.writestr('mergedimage.png', b.getvalue())

actor = []
for src in source_cells('goku-howl.generated.png', 200):
    scaled = src.resize((86, 115), NN); box = scaled.getbbox()
    cell = Image.new('RGBA', (96, 96)); cell.alpha_composite(scaled, (5, 86-box[3])); actor.append(cell)
sole = actor[0].crop((16, 80, 80, 86))
for cell in actor:
    cell.paste((0, 0, 0, 0), (16, 80, 80, 86)); cell.alpha_composite(sole, (16, 80))
actor, actor_palette = palette_map(actor, 24)

fx = []
for src in source_cells('howl-apparition.generated.png', 180):
    # Preserve authored size progression against one common 384x512 source cell.
    # The generated cell origin (192,256) maps to native pivot (64,64).
    resized = src.resize((112, 149), NN)
    cell = Image.new('RGBA', (128, 128)); cell.alpha_composite(resized, (8, -10)); fx.append(cell)
fx, fx_palette = palette_map(fx, 16)

for name, cells, n in [('goku-howlcast', actor, 96), ('howl-apparition', fx, 128)]:
    image = pack(cells, n); image.save(P / f'{name}.v01.png')
    image.resize((image.width*4, image.height*4), NN).save(P / f'{name}.v01.4x.png')
    write_ora(f'{name}.v01.ora', image)

review = Image.new('RGBA', (552, 552), '#20262c'); draw = ImageDraw.Draw(review); font = ImageFont.load_default()
def label(x, y, text):
    mask = Image.new('1', (540, 14)); ImageDraw.Draw(mask).text((0, 0), text, font=font, fill=1)
    review.paste('#ddd8cf', (x, y), mask)
label(8, 4, 'GOKU HOWL V01 / BREATH, HOWL AND APPARITION KEYS')
for cells, n, y0, prefix in [(actor, 96, 24, 'GH'), (fx, 128, 256, 'HF')]:
    for i, cell in enumerate(cells):
        x = 8 + (i%4)*136; y = y0 + (i//4)*(n+16)
        draw.rectangle((x-1, y-1, x+n, y+n), outline='#777777')
        review.alpha_composite(cell, (x, y)); label(x, y+n+2, f'{prefix}{i+1:02d}')
review.save(P / 'review.v01.png'); review.resize((2208, 2208), NN).save(P / 'review.v01.4x.png')

meta = {
  'action':'Goku: Howl', 'version':1, 'duration_ms':4200, 'fps':60, 'loop':False,
  'terminal':'apparition and status light hidden; Goku ready; all target placeholders settled',
  'scene':{'native':[384,216],'output':[1536,864],'origin':'top-left','baseline':180,'safe_bounds_inclusive':[8,8,375,207],
           'actor_feet':[280,180],'effect_pivot':[120,142],'target_feet':[[88,180],[120,164],[152,180]],'facing':'left'},
  'atlases':{},
  'actor_track':[{'frame':f,'ms':ms} for f,ms in [(0,400),(1,300),(2,300),(3,280),(4,600),(5,300),(6,320),(7,300),(0,1400)]],
  'effect_track':[{'frame':i,'ms':ms} for i,ms in enumerate([180,200,250,350,400,420,320,280])],
  'effect_start_ms':900, 'effect_hide_ms':3300,
  'cues':[{'name':'breath','ms':700},{'name':'howl','ms':900},{'name':'attack_down','ms':1900,'targets':'all enemies','rule':'attack -20% for 3 target turns'},
          {'name':'effect_clear','ms':3300},{'name':'action_complete','ms':4200}],
  'gameplay_events':'The standalone preview dispatches one attack_down cue only. It does not alter combat stats, status duration, HP or balance.',
  'motion':{
    'actor_x_keys':[[0,280],[4200,280]],
    'effect_x_keys':[[900,250],[1080,235],[1280,205],[1530,160],[1880,120],[3300,120]],
    'effect_y_keys':[[900,138],[1280,136],[1530,142],[3300,142]],
    'target_group_x_keys':[[0,0],[1880,0],[2020,-4],[2400,-2],[2750,0],[4200,0]],
    'target_group_y_keys':[[0,0],[1880,0],[2040,-3],[2400,1],[2750,0],[4200,0]],
    'interpolation':'smoothstep, rounded to native integer pixels; no random shake',
    'drawn_vs_runtime':'Eight unique actor drawings and eight unique apparition drawings. Runtime only translates the effect, eases one group response, and fades the separate light layer.'},
  'layers':[
    {'name':'background','resolution':[384,216],'alpha':'opaque','blend':'source-over','filter':'nearest','preview_scale':4,'order':0},
    {'name':'rear howl light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2,'order':1},
    {'name':'targets, actor, apparition and status marks','resolution':[384,216],'alpha':[0,255],'blend':'source-over','filter':'nearest','preview_scale':4,'order':2},
    {'name':'foreground breath light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2,'order':3}],
  'status':{'reference_available':True,'specified':True,'generated_built':True,'exported':False,'technically_checked':False,'artistically_approved':False,'engine_tested':False}
}
states = {
 'goku-howlcast':['ready','draw breath','open chest','release howl','howl apex','sustain','exhale recoil','settle'],
 'howl-apparition':['breath knot','small jaw','opening jaw','apparition apex','crossing bands','weakening collar','broken collar','residue']
}
for name, cells, n, palette, prefix, pivot in [
    ('goku-howlcast', actor, 96, actor_palette, 'GH', [48,86]),
    ('howl-apparition', fx, 128, fx_palette, 'HF', [64,64])]:
    meta['atlases'][name] = {'file':f'{name}.v01.png','size':[n*4,n*2],'cell':[n,n],'columns':4,'rows':2,'gutter':0,'outer_margin':0,
      'safe_bounds_inclusive':[8,8,n-9,n-9],'palette':palette,'alpha':[0,255],
      'frames':[{'id':f'{prefix}{i+1:02d}','row':i//4+1,'column':i%4+1,'rect':[i%4*n,i//4*n,n,n],
                 'pivot':pivot,'bounds_exclusive':list(cell.getbbox()),'state':states[name][i]} for i,cell in enumerate(cells)]}
meta['source'] = {
 'goku_howl_generated_sha256':hashlib.sha256((P/'source/goku-howl.generated.png').read_bytes()).hexdigest(),
 'howl_apparition_generated_sha256':hashlib.sha256((P/'source/howl-apparition.generated.png').read_bytes()).hexdigest(),
 'new_drawings':16, 'reused_raster':'target-context.png from Goku Quake v01, displayed three times as labeled secondary placeholders'}
(P/'timeline.v01.json').write_text(json.dumps(meta, indent=2) + '\n')
print('Built eight new Goku Howl poses and eight new apparition drawings.')
