from pathlib import Path
from PIL import Image
import numpy as np
import json, hashlib, subprocess, sys

P=Path(__file__).resolve().parent;F=Path(sys.argv[1])
m=json.loads((P/"timeline.v01.json").read_text());results={}
for name in ["tetsugi-counter","counter-ward"]:
    spec=m["atlases"][name];image=Image.open(P/spec["file"]).convert("RGBA");a=np.array(image)
    assert list(image.size)==spec["size"] and set(np.unique(a[:,:,3]))=={0,255}
    colours={"#%02X%02X%02X"%tuple(x) for x in a[a[:,:,3]>0,:3]};assert colours<=set(spec["palette"])
    for i,frame in enumerate(spec["frames"]):
        x,y,w,h=frame["rect"];assert (x,y)==((i%4)*w,(i//4)*h)
        box=image.crop((x,y,x+w,y+h)).getbbox();assert list(box)==frame["bounds_exclusive"]
        assert box[0]>=8 and box[1]>=8 and box[2]<=w-8 and box[3]<=h-8
        assert frame["pivot"]==([48,87] if w==96 else [64,64])
    enlarged=np.array(Image.open(P/f"{name}.v01.4x.webp").convert("RGBA"))
    assert np.array_equal(enlarged,np.repeat(np.repeat(a,4,0),4,1))
    manifest=json.loads((P/"source/layers"/f"{name}.layers.json").read_text());composite=Image.new("RGBA",image.size)
    for label in manifest["order"]:composite.alpha_composite(Image.open(P/manifest["files"][label]).convert("RGBA"))
    assert np.array_equal(np.array(composite),a)
    results[name]={"dimensions":list(image.size),"frames":8,"colours":len(colours),"binary_alpha":True,"bounds_and_anchors":True,"exact_4x_lossless_webp":True,"editable_layers_recompose_exactly":True}

assert [f["bounds_exclusive"][3] for f in m["atlases"]["tetsugi-counter"]["frames"]]==[86]*8
native=np.array(Image.open(P/"scene.pixel-native.v01.png").convert("RGBA"));four=np.array(Image.open(P/"scene.pixel-4x.v01.webp").convert("RGBA"))
assert np.array_equal(four,np.repeat(np.repeat(native,4,0),4,1))
assert Image.open(P/"review.v01.webp").size==(424,436)
assert np.array_equal(np.array(Image.open(F/"0000.png")),np.array(Image.open(F/"0239.png")))

video=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(P/"tetsugi-counter.v01.mp4")]))["streams"][0]
assert video["nb_frames"]=="240" and video["r_frame_rate"]=="60/1" and float(video["duration"])==4.0
assert video["width"]==384 and video["height"]==216
subprocess.run(["ffmpeg","-v","error","-i",str(P/"tetsugi-counter.v01.mp4"),"-f","null","-"],check=True)

html=(P/"tetsugi-counter.v01.html").read_text()
for required in ['id="replay"','id="pause"','value="0.5"','value="light"','id="seek"','src="render.js"','tetsugi-counter.v01.png','counter-ward.v01.png']:assert required in html
assert "http://" not in html and "https://" not in html and "data:image" not in html
assert sum(e["name"]=="counter_armed" for e in m["gameplay_events"])==1

results.update({
 "actor_common_baseline":{"lowest_occupied_row":85,"pivot_y":87,"all_frames_match":True},
 "scene_exact_4x_lossless_webp":True,
 "separated_layers":{"pixel":[384,216],"smooth_light":[768,432]},
 "mp4":{"decoded_frames":240,"dimensions":[384,216],"fps":60,"duration_ms":4000},
 "terminal_matches_initial_pixels":True,
 "offline_package_player_controls_present":True,
 "gameplay_event_count":1,
 "runtime":json.loads((P/"runtime-validation.json").read_text()),
 "rendered_layers":json.loads((P/"render-validation.json").read_text()),
 "visual_review":{"complete_continuous_review":False,"matched_reference_continuous_playback":False,"generated_sources_and_contact_sheet_inspected":True,"sampled_video_frames_inspected":True,"light_dark_stills_reviewed":True,"artistic_approval":False,"engine_tested":False,"live_playback":"Unavailable in this workspace; rendered frames and sampled reference windows were inspected, so package remains a playable draft","browser_controls_live_verified":False},
 "status":"built, exported, and technically checked; incomplete continuous visual review; draft",
 "missing_formats":["APNG","GIF","OpenRaster","raw full-resolution generator sheets"]
})
m["status"]["technically_checked"]=True
(P/"timeline.v01.json").write_text(json.dumps(m,indent=2)+"\n")
player=P/"tetsugi-counter.v01.html";player.write_text(player.read_text().replace('"technically_checked":false','"technically_checked":true'))
results["sha256"]={str(path.relative_to(P)):hashlib.sha256(path.read_bytes()).hexdigest() for path in sorted(P.rglob("*")) if path.is_file() and path.name!="validation.v01.json"}
(P/"validation.v01.json").write_text(json.dumps(results,indent=2)+"\n")
print(json.dumps({k:v for k,v in results.items() if k!="sha256"},indent=2))
