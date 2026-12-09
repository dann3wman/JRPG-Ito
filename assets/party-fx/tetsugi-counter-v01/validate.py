from pathlib import Path
from PIL import Image, ImageSequence
import numpy as np
import json, zipfile, io, hashlib, subprocess, sys

P=Path(__file__).resolve().parent;F=Path(sys.argv[1])
m=json.loads((P/"timeline.v01.json").read_text());results={}
for name in ["tetsugi-counter","counter-ward"]:
    spec=m["atlases"][name];image=Image.open(P/spec["file"]).convert("RGBA");a=np.array(image)
    assert list(image.size)==spec["size"];assert set(np.unique(a[:,:,3]))=={0,255}
    colours={"#%02X%02X%02X"%tuple(x) for x in a[a[:,:,3]>0,:3]};assert colours<=set(spec["palette"])
    for i,frame in enumerate(spec["frames"]):
        x,y,w,h=frame["rect"];assert (x,y)==((i%4)*w,(i//4)*h)
        cell=image.crop((x,y,x+w,y+h));box=cell.getbbox();assert list(box)==frame["bounds_exclusive"]
        assert box[0]>=8 and box[1]>=8 and box[2]<=w-8 and box[3]<=h-8
        assert frame["pivot"]==([48,87] if w==96 else [64,64])
    enlarged=np.array(Image.open(P/f"{name}.v01.4x.png"))
    assert np.array_equal(enlarged,np.repeat(np.repeat(a,4,0),4,1))
    with zipfile.ZipFile(P/f"{name}.v01.ora") as archive:
        assert archive.read("mimetype")==b"image/openraster";composite=Image.new("RGBA",image.size)
        for j in [3,2,1]:composite.alpha_composite(Image.open(io.BytesIO(archive.read(f"data/layer{j}.png"))).convert("RGBA"))
        assert np.array_equal(np.array(composite),a)
        assert np.array_equal(np.array(Image.open(io.BytesIO(archive.read("mergedimage.png")))),a)
    results[name]={"dimensions":list(image.size),"frames":8,"colours":len(colours),"binary_alpha":True,"bounds_and_anchors":True,"exact_4x":True,"ora_recomposes_exactly":True}

actor_bottoms=[f["bounds_exclusive"][3] for f in m["atlases"]["tetsugi-counter"]["frames"]]
assert actor_bottoms==[86]*8
for native,enlarged in [("review.v01.png","review.v01.4x.png"),("scene.pixel-native.v01.png","scene.pixel-4x.v01.png")]:
    a=np.array(Image.open(P/native));assert np.array_equal(np.array(Image.open(P/enlarged)),np.repeat(np.repeat(a,4,0),4,1))

apng=Image.open(P/"tetsugi-counter.v01.apng");total=0;slot=0
for frame in ImageSequence.Iterator(apng):
    duration=frame.info["duration"];total+=duration;count=round(duration*60/1000)
    assert abs(count*1000/60-duration)<.001
    rgba=np.array(frame.convert("RGBA"))
    for _ in range(count):
        assert np.array_equal(rgba,np.array(Image.open(F/f"{slot:04d}.png").convert("RGBA")));slot+=1
assert slot==240 and abs(total-4000)<.001
assert np.array_equal(np.array(Image.open(F/"0000.png")),np.array(Image.open(F/"0239.png")))

gif=Image.open(P/"tetsugi-counter.v01.gif");gif_ms=sum(frame.info["duration"] for frame in ImageSequence.Iterator(gif));assert gif_ms==4000
video=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(P/"tetsugi-counter.v01.mp4")]))["streams"][0]
assert video["nb_frames"]=="240" and video["r_frame_rate"]=="60/1" and float(video["duration"])==4.0
subprocess.run(["ffmpeg","-v","error","-i",str(P/"tetsugi-counter.v01.mp4"),"-f","null","-"],check=True)

html=(P/"tetsugi-counter.v01.html").read_text()
for required in ['id="replay"','id="pause"','value="0.5"','value="light"','id="seek"','data:image/png;base64,']:assert required in html
assert "http://" not in html and "https://" not in html
assert sum(e["name"]=="counter_armed" for e in m["gameplay_events"])==1

results.update({
 "actor_common_baseline":{"lowest_occupied_row":85,"pivot_y":87,"all_frames_match":True},
 "review_and_scene_exact_4x":True,
 "separated_layers":{"pixel":[384,216],"smooth_light":[768,432]},
 "apng":{"decoded_frames":apng.n_frames,"expanded_render_slots":240,"duration_ms":total,"all_rgba_matches_renderer":True,"num_plays":apng.info.get("loop")},
 "gif":{"decoded_frames":gif.n_frames,"duration_ms":gif_ms,"role":"quantised 2x viewing derivative; not palette authority"},
 "mp4":{"decoded_frames":240,"fps":60,"duration_ms":4000},
 "terminal_matches_initial_pixels":True,
 "self_contained_player_controls_present":True,
 "gameplay_event_count":1,
 "runtime":json.loads((P/"runtime-validation.json").read_text()),
 "rendered_layers":json.loads((P/"render-validation.json").read_text()),
 "visual_review":{"complete_continuous_review":False,"matched_reference_continuous_playback":False,"generated_sources_and_contact_sheet_inspected":True,"sampled_video_frames_inspected":True,"light_dark_stills_reviewed":True,"ora_reopened_programmatically":True,"artistic_approval":False,"engine_tested":False,"live_playback":"Unavailable in this workspace; rendered frames and sampled reference windows were inspected, so package remains a playable draft","browser_controls_live_verified":False},
 "status":"built, exported, and technically checked; incomplete continuous visual review; draft",
 "missing_formats":[]
})
m["status"]["technically_checked"]=True
(P/"timeline.v01.json").write_text(json.dumps(m,indent=2)+"\n")
player=P/"tetsugi-counter.v01.html";player.write_text(player.read_text().replace('"technically_checked":false','"technically_checked":true'))
results["sha256"]={str(path.relative_to(P)):hashlib.sha256(path.read_bytes()).hexdigest() for path in sorted(P.rglob("*")) if path.is_file() and path.name!="validation.v01.json"}
(P/"validation.v01.json").write_text(json.dumps(results,indent=2)+"\n")
print(json.dumps({k:v for k,v in results.items() if k!="sha256"},indent=2))
