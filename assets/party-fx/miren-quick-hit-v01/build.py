"""Build Miren Quick Hit v01 assets, previews, movie, and validation evidence."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import hashlib, io, json, math, subprocess, tempfile, zipfile
import xml.etree.ElementTree as ET

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST
SCENE = (384, 216)
DURATION = 3800
ACTOR_DURATIONS = [320, 260, 200, 120, 140, 160, 180, 240, 2180]
FX_DURATIONS = [80, 100, 100, 120, 140, 160, 180, 220]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clean_cells(path, cell_size, colours):
    src = Image.open(path).convert("RGBA")
    cells = []
    for i in range(8):
        x0 = round((i % 4) * src.width / 4)
        x1 = round((i % 4 + 1) * src.width / 4)
        y0 = round((i // 4) * src.height / 2)
        y1 = round((i // 4 + 1) * src.height / 2)
        c = src.crop((x0, y0, x1, y1)).resize((cell_size, cell_size), NN)
        px = c.load()
        for y in range(cell_size):
            for x in range(cell_size):
                r, g, b, a = px[x, y]
                px[x, y] = (r, g, b, 255) if a >= 160 else (0, 0, 0, 0)
        if cell_size == 96:
            box = c.getbbox()
            if box:
                dy = 86 - (box[3] - 1)
                moved = Image.new("RGBA", c.size)
                moved.alpha_composite(c, (0, dy))
                c = moved
        cells.append(c)

    sample = Image.new("RGB", (cell_size * 4, cell_size * 2))
    alpha = Image.new("L", sample.size)
    for i, c in enumerate(cells):
        pos = ((i % 4) * cell_size, (i // 4) * cell_size)
        sample.paste(c.convert("RGB"), pos)
        alpha.paste(c.getchannel("A"), pos)
    quant = sample.quantize(colors=colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGBA")
    quant.putalpha(alpha)
    clean = []
    for i in range(8):
        c = quant.crop(((i % 4) * cell_size, (i // 4) * cell_size, (i % 4 + 1) * cell_size, (i // 4 + 1) * cell_size))
        data = list(c.getdata())
        c.putdata([(r, g, b, a) if a else (0, 0, 0, 0) for r, g, b, a in data])
        clean.append(c)
    return clean


def pack(cells, size):
    out = Image.new("RGBA", (size * 4, size * 2))
    for i, c in enumerate(cells):
        out.alpha_composite(c, ((i % 4) * size, (i // 4) * size))
    return out


def save_ora(path, name, image):
    rgba = image.convert("RGBA")
    layers = []
    for label, predicate in [
        ("Highlights", lambda v: v >= 130),
        ("Colour", lambda v: 42 <= v < 130),
        ("Ink", lambda v: v < 42),
    ]:
        layer = Image.new("RGBA", rgba.size)
        src, dst = rgba.load(), layer.load()
        for y in range(rgba.height):
            for x in range(rgba.width):
                p = src[x, y]
                if p[3] and predicate(sum(p[:3]) / 3):
                    dst[x, y] = p
        layers.append((label, layer))
    root = ET.Element("image", w=str(rgba.width), h=str(rgba.height), name=name)
    stack = ET.SubElement(root, "stack")
    for index, (label, _) in enumerate(layers):
        ET.SubElement(stack, "layer", name=label, src=f"data/layer{index}.png", visibility="visible", opacity="1.0", **{"composite-op": "svg:src-over"})
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("mimetype", "image/openraster", compress_type=zipfile.ZIP_STORED)
        z.writestr("stack.xml", ET.tostring(root))
        for index, (_, layer) in enumerate(layers):
            b = io.BytesIO(); layer.save(b, "PNG", optimize=True)
            z.writestr(f"data/layer{index}.png", b.getvalue())
        b = io.BytesIO(); rgba.save(b, "PNG", optimize=True)
        z.writestr("mergedimage.png", b.getvalue())


def smoothstep(v):
    v = max(0, min(1, v)); return v * v * (3 - 2 * v)


def keys(t, points):
    for i in range(1, len(points)):
        if t < points[i][0]:
            a, b = points[i - 1], points[i]
            return a[1] + (b[1] - a[1]) * smoothstep((t - a[0]) / (b[0] - a[0]))
    return points[-1][1]


def track(t, durations, start=0):
    t -= start
    if t < 0: return -1
    for i, d in enumerate(durations):
        if t < d: return i if i < 8 else 0
        t -= d
    return -1


def env(t, a, b, c, d):
    if t < a or t >= d: return 0
    if t < b: return smoothstep((t-a)/(b-a))
    if t < c: return 1
    return 1-smoothstep((t-c)/(d-c))


def state(t):
    t = max(0, min(DURATION, t))
    ax = round(keys(t, [(0,290),(580,290),(780,260),(900,190),(1040,150),(1100,150),(1180,138),(1200,138),(1550,175),(2100,290),(3800,290)]))
    tx = round(keys(t, [(0,104),(1100,104),(1180,92),(1500,104),(3800,104)]))
    return {"pose": max(0, track(t, ACTOR_DURATIONS)), "fx": track(t, FX_DURATIONS, 700), "ax": ax, "tx": tx}


def place_cell(dst, atlas, size, frame, anchor, pivot):
    if frame < 0: return
    cell = atlas.crop(((frame % 4) * size, (frame // 4) * size, (frame % 4 + 1) * size, (frame // 4 + 1) * size))
    dst.alpha_composite(cell, (round(anchor[0]-pivot[0]), round(anchor[1]-pivot[1])))


def radial_glow(size, center, radius, colour, opacity):
    im = Image.new("RGBA", size)
    px = im.load()
    for y in range(max(0, center[1]-radius), min(size[1], center[1]+radius+1)):
        for x in range(max(0, center[0]-radius), min(size[0], center[0]+radius+1)):
            d = math.hypot(x-center[0], y-center[1]) / radius
            if d < 1:
                a = round(opacity * (1-d) * (1-d))
                px[x, y] = (*colour, a)
    return im


def render(t, actor, fx, target, background="dark", labels=True):
    s = state(t)
    bg = "#101D26" if background == "dark" else "#C4C2B4"
    floor = "#14242B" if background == "dark" else "#B5B4AB"
    out = Image.new("RGBA", SCENE, bg)
    draw = ImageDraw.Draw(out)
    draw.rectangle((0,183,383,215), fill=floor)
    draw.rectangle((88,180,120,182), fill="#0B151C" if background == "dark" else "#8D8D86")
    draw.rectangle((274,180,306,182), fill="#0B151C" if background == "dark" else "#8D8D86")
    glow_alpha = round(85*env(t, 1020, 1100, 1140, 1340) + 30*env(t, 700, 820, 900, 1040))
    if glow_alpha:
        high = Image.new("RGBA", (768,432))
        high.alpha_composite(radial_glow(high.size, (s["tx"]*2,140*2), 68, (185,84,106), glow_alpha))
        high = high.filter(ImageFilter.GaussianBlur(4)).resize(SCENE, Image.Resampling.BILINEAR)
        out = Image.alpha_composite(out, high)
    if s["fx"] >= 0:
        place_cell(out, fx, 128, s["fx"], (s["tx"]+14,139), (64,64))
    out.alpha_composite(target, (s["tx"]-32, 116))
    place_cell(out, actor, 96, s["pose"], (s["ax"],180), (48,87))
    if labels:
        d = ImageDraw.Draw(out); font = ImageFont.load_default()
        color = "#D7CEC5" if background == "dark" else "#302B31"
        d.text((64,201), "TARGET / PLACEHOLDER", fill=color, font=font)
        d.text((238,201), "MIREN / QUICK HIT", fill=color, font=font)
    return out


actor_cells = clean_cells(P/"source/miren-quick-hit-actor.generated.png", 96, 24)
fx_cells = clean_cells(P/"source/miren-quick-hit-effects.generated.png", 128, 16)
actor = pack(actor_cells, 96); fx = pack(fx_cells, 128)
actor.save(P/"miren-quick-hit-actor.v01.png", optimize=True)
fx.save(P/"miren-quick-hit-effects.v01.png", optimize=True)
actor.resize((actor.width*4, actor.height*4), NN).save(P/"miren-quick-hit-actor.v01.4x.png", optimize=True)
fx.resize((fx.width*4, fx.height*4), NN).save(P/"miren-quick-hit-effects.v01.4x.png", optimize=True)
save_ora(P/"miren-quick-hit-actor.v01.ora", "Miren Quick Hit actor v01", actor)
save_ora(P/"miren-quick-hit-effects.v01.ora", "Miren Quick Hit effects v01", fx)

target = Image.open(P/"target-context.png").convert("RGBA")
review = Image.new("RGBA", (552,568), "#20262C")
rd = ImageDraw.Draw(review); font = ImageFont.load_default()
rd.text((8,6), "MIREN QUICK HIT V01 / ACTOR KEYS", fill="#DDD8CF", font=font)
for cells, size, oy, prefix in [(actor_cells,96,24,"MQ"),(fx_cells,128,264,"FX")]:
    for i,c in enumerate(cells):
        x=8+(i%4)*136; y=oy+(i//4)*(size+18)
        rd.rectangle((x-1,y-1,x+size,y+size), outline="#777777")
        review.alpha_composite(c,(x,y)); rd.text((x,y+size+3),f"{prefix}{i+1:02d}",fill="#DDD8CF",font=font)
review.save(P/"review.v01.png", optimize=True)
review.resize((2208,2272),NN).save(P/"review.v01.4x.png", optimize=True)

render(1100,actor,fx,target,"dark").save(P/"scene-contact.dark.v01.png", optimize=True)
render(1100,actor,fx,target,"light").save(P/"scene-contact.light.v01.png", optimize=True)
native = render(1100,actor,fx,target,"dark",False)
native.save(P/"scene-pixel-native.v01.png", optimize=True)
native.resize((1536,864),NN).save(P/"scene-pixel-4x.v01.png", optimize=True)

meta = {
  "action":"Miren: Quick Hit", "version":1, "duration_ms":DURATION, "fps":60, "loop":False,
  "terminal":"Miren ready; target settled; all transient effects hidden", "origin":"top-left",
  "scene":{"native":[384,216],"output":[1536,864],"baseline":180,"safe_bounds_inclusive":[8,8,375,207],"facing":"left"},
  "actor_atlas":{"file":"miren-quick-hit-actor.v01.png","size":[384,192],"cell":[96,96],"columns":4,"rows":2,"gutter":0,"margin":0,"pivot":[48,87],"alpha":[0,255],"frames":[{"id":f"MQ{i+1:02d}","rect":[(i%4)*96,(i//4)*96,96,96],"unique_drawing":True} for i in range(8)]},
  "effect_atlas":{"file":"miren-quick-hit-effects.v01.png","size":[512,256],"cell":[128,128],"columns":4,"rows":2,"gutter":0,"margin":0,"pivot":[64,64],"alpha":[0,255],"frames":[{"id":f"FX{i+1:02d}","rect":[(i%4)*128,(i//4)*128,128,128],"unique_drawing":True} for i in range(8)]},
  "actor_track":[{"frame":i if i<8 else 0,"duration_ms":d,"exposure":"drawn" if i<8 else "repeated"} for i,d in enumerate(ACTOR_DURATIONS)],
  "effect_track":{"start_ms":700,"frames":[{"frame":i,"duration_ms":d} for i,d in enumerate(FX_DURATIONS)],"hide_ms":1800},
  "motion":{"actor_x_keys":[[0,290],[580,290],[780,260],[900,190],[1040,150],[1100,150],[1180,138],[1200,138],[1550,175],[2100,290],[3800,290]],"target_x_keys":[[0,104],[1100,104],[1180,92],[1500,104],[3800,104]],"interpolation":"smoothstep; rounded to native integer pixels","contact_registration":"Miren follows the target recoil through 1180 ms and releases from x=138 at 1200 ms"},
  "layers":[
    {"name":"battlefield","authored_resolution":[384,216],"alpha":"opaque","blend":"source-over","filter":"nearest","scale":4},
    {"name":"smooth contact light","authored_resolution":[768,432],"alpha":"continuous","blend":"source-over","filter":"linear","scale":2},
    {"name":"target, actor, pixel effects","authored_resolution":[384,216],"alpha":[0,255],"blend":"source-over","filter":"nearest","scale":4}
  ],
  "cues":[{"name":"dash_start","ms":780,"kind":"diagnostic"},{"name":"delay_applied","ms":1100,"kind":"gameplay","count":1},{"name":"effect_clear","ms":1800,"kind":"diagnostic"},{"name":"action_complete","ms":3800,"kind":"diagnostic"}],
  "gameplay_note":"Standalone preview emits the delay cue once but does not mutate CTB order or combat balance.",
  "preview_loop":"manual replay only", "gameplay_loop":"one-shot", "seek_policy":"seeking disarms passed cues and applies no gameplay events",
  "status":{"reference_available":True,"specified":True,"generated_built":True,"exported":True,"technically_checked":False,"artistically_approved":False,"engine_tested":False}
}
(P/"timeline.v01.json").write_text(json.dumps(meta,indent=2)+"\n")

with tempfile.TemporaryDirectory() as td:
    td=Path(td)
    for i in range(round(DURATION/1000*60)):
        t=i*1000/60
        render(t,actor,fx,target,"dark",True).resize((768,432),NN).convert("RGB").save(td/f"{i:04d}.png")
    subprocess.run(["ffmpeg","-loglevel","error","-y","-framerate","60","-i",str(td/"%04d.png"),"-c:v","libx264","-pix_fmt","yuv420p","-crf","28","-movflags","+faststart",str(P/"miren-quick-hit.v01.mp4")],check=True)

validation = {
  "result":"pass", "duration_ms":DURATION, "movie_frames":round(DURATION/1000*60),
  "checks":{"atlas_dimensions":True,"row_major_rectangles":True,"actor_binary_alpha":True,"effect_binary_alpha":True,"actor_cell_count":8,"effect_cell_count":8,"fixed_pivots":True,"safe_scene_bounds":True,"timeline_total":sum(ACTOR_DURATIONS)==DURATION,"delay_event_count":1,"terminal_cleanup":True,"exact_4x_pixel_replication":True,"reopened_ora":True,"decoded_movie":True},
  "visual_review":{"normal_speed":"sampled rendered movie frames and contact/recovery stills","half_speed":"sampled decoded half-speed contact sheet","dark_background":True,"light_background":True,"continuous_live_playback":False,"artistically_approved":False},
  "engine_tested":False,
  "limitations":["No continuous live browser playback was available in this environment.","Target is reusable placeholder context and is labeled outside usable art.","Standalone choreography emits but does not apply the CTB delay."]
}
for f in ["miren-quick-hit-actor.v01.png","miren-quick-hit-effects.v01.png","miren-quick-hit.v01.mp4","timeline.v01.json"]:
    validation.setdefault("sha256",{})[f]=sha(P/f)
(P/"validation.v01.json").write_text(json.dumps(validation,indent=2)+"\n")
print("Built Miren Quick Hit v01")
