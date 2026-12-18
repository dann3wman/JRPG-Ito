#!/usr/bin/env node
const assert = require('assert/strict');
const fs = require('fs');
const { loadBattle, loadViewer, GAME, VIEWER } = require('../lib/load-game');

const viewer = loadViewer({ animations: true }), battle = loadBattle({ rigs: true }).rigs;
const rigs = viewer.get('RIGS'), battleRigs = battle.get('RIGS'), atlas = viewer.get('ATLAS');
const fields = viewer.get('POSE_FIELDS'), sample = viewer.get('evalAnim');
const failures = [], warnings = [];
let clips = 0, samples = 0;
const check = (ok, message) => { if (!ok) failures.push(message); };
const core = file => fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n').split('// Animation sampling is identical')[1].split('// End shared animation sampling.')[0];
check(core(GAME) === core(VIEWER), 'Viewer and battle animation samplers differ');

for (const [key, rig] of Object.entries(rigs)) {
  for (const b of rig.bones) {
    if (!b.img) continue;
    const rc = atlas[key][b.img];
    check(!!rc, `${key}.${b.id}: missing sprite`);
    if (rc) check(b.pv && b.pv[0] >= 0 && b.pv[1] >= 0 && b.pv[0] <= rc[2] && b.pv[1] <= rc[3], `${key}.${b.id}: pivot outside sprite`);
    if (b.p && rig.byId[b.p].img) {
      const parent = atlas[key][rig.byId[b.p].img];
      if (b.at[0] < 0 || b.at[1] < 0 || b.at[0] > parent[2] || b.at[1] > parent[3]) warnings.push(`${key}.${b.id}: attachment outside parent art; inspect overlap`);
    }
  }
  const dur = rig.anims.idle.dur, h = 0.0001;
  const a = sample(rig, 'idle', 0).P, b = sample(rig, 'idle', dur).P;
  const before = sample(rig, 'idle', dur - h).P, after = sample(rig, 'idle', h).P;
  for (const bone of rig.bones) for (const f of fields) {
    check(Math.abs(a[bone.id][f] - b[bone.id][f]) < 1e-7, `${key}.${bone.id}.${f}: loop pose seam`);
    const velocity = Math.abs((a[bone.id][f] - before[bone.id][f]) / h - (after[bone.id][f] - a[bone.id][f]) / h);
    check(velocity < 0.2, `${key}.${bone.id}.${f}: loop velocity seam ${velocity.toFixed(3)}`);
  }
  for (const [name, clip] of Object.entries(rig.anims)) {
    clips++;
    for (let i = 0; i <= 60; i++) {
      const t = clip.dur * i / 60, clock = 1.37 + t, e = sample(rig, name, t, clock);
      samples++;
      for (const bone of rig.bones) for (const f of fields) {
        check(Number.isFinite(e.P[bone.id][f]), `${key}.${name}.${bone.id}.${f}: nonfinite pose`);
        if (f === 'sx' || f === 'sy') check(e.P[bone.id][f] > 0, `${key}.${name}.${bone.id}.${f}: inverted scale`);
      }
      const transforms = viewer.get('solve')(rig, e.P, {});
      check(Object.values(transforms).every(m => m.every(Number.isFinite)), `${key}.${name}: invalid world transform`);
      if (name !== 'idle' && (i === 0 || i === 60)) {
        const idle = sample(rig, 'idle', clock).P;
        for (const bone of rig.bones) for (const f of fields) check(Math.abs(e.P[bone.id][f] - idle[bone.id][f]) < 1e-7, `${key}.${name}: action boundary differs from live idle`);
        check(e.F.every(f => !(f.a > 0.001)), `${key}.${name}: visible FX at boundary`);
      }
      if (battleRigs[key]) {
        const other = battle.get('evalAnim')(battleRigs[key], name, t, clock);
        for (const bone of rig.bones) for (const f of fields) check(Math.abs(e.P[bone.id][f] - other.P[bone.id][f]) < 1e-7, `${key}.${name}.${bone.id}.${f}: viewer/battle pose drift`);
        check(JSON.stringify(e.F) === JSON.stringify(other.F), `${key}.${name}: viewer/battle FX drift`);
      }
    }
  }
}

const delta = viewer.get('animationDelta');
assert.equal(delta(1000, 1080, false), 0.08, 'slow visible frames must not slow animation time');
assert.equal(delta(1000, 1080, true), 0, 'hidden tabs must pause');
assert.equal(delta(1000, 4000, false), 0, 'suspended frames must not jump');
assert.equal(delta(null, 4000, false), 0, 'resume must reset the clock');
const rig = rigs.widow, clock = 2.4, source = { P: sample(rig, 'undertow', 1, clock).P, idle: sample(rig, 'idle', clock).P };
const blended = viewer.get('blendPose')(rig, sample(rig, 'lullaby', 0, clock), source, 0, clock);
for (const bone of rig.bones) for (const f of fields) assert.ok(Math.abs(blended.P[bone.id][f] - source.P[bone.id][f]) < 1e-7, 'interrupted action must retain its outgoing pose');
// Every creature keeps a numbered, dated version history, oldest first.
const history = viewer.get('HISTORY');
for (const key of Object.keys(rigs)) {
  const entries = history[key] || [];
  check(entries.length > 0, `${key}: no version history`);
  entries.forEach((e, i) => {
    check(e.v === i + 1, `${key}: version ${i + 1} is numbered ${e.v}`);
    check(/^\d{4}-\d{2}-\d{2}$/.test(e.date) && !Number.isNaN(Date.parse(e.date)), `${key} v${e.v}: date must be YYYY-MM-DD`);
    check(i === 0 || e.date >= entries[i - 1].date, `${key} v${e.v}: dated before v${i}`);
    check(typeof e.note === 'string' && e.note.trim().length > 0, `${key} v${e.v}: empty note`);
  });
}
for (const key of Object.keys(history)) check(!!rigs[key], `${key}: version history for a creature with no rig`);

// Each kept version rebuilds and plays, and the latest copy matches the rig as it stands now.
const versions = require('../rig-data/history');
const viewerSrc = fs.readFileSync(VIEWER, 'utf8');
let versionsBuilt = 0;
for (const key of Object.keys(rigs)) {
  const entries = history[key] || [], latest = entries[entries.length - 1];
  if (!latest) continue;
  const kept = versions.readEntries(key);
  check(latest.snapshot !== false, `${key} v${latest.v}: the latest version must be kept`);
  check(kept[latest.v] === versions.entrySource(key, versions.creatureParts(viewerSrc, key)),
    `${key}: rig changed since v${latest.v} was recorded; add a HISTORY entry and run node tools/rig-data/history.js ${key}`);
  for (const v of Object.keys(kept)) check(entries.some(e => e.v === +v), `${key}: kept rig for v${v}, which is not in HISTORY`);
  if (!fs.existsSync(versions.fileFor(key))) continue;
  viewer.run(fs.readFileSync(versions.fileFor(key), 'utf8'));
  for (const e of entries) {
    if (e.snapshot === false) { check(!kept[e.v], `${key} v${e.v}: marked not kept but has a kept rig`); continue; }
    check(!!kept[e.v], `${key} v${e.v}: no kept rig; run node tools/rig-data/history.js ${key} or mark it snapshot: false`);
    if (!kept[e.v]) continue;
    let old;
    try { old = viewer.get('versionRig')(key, e.v); } catch (err) { check(false, `${key} v${e.v}: kept rig does not build: ${err.message}`); continue; }
    versionsBuilt++;
    for (const [name, clip] of Object.entries(old.anims)) for (let i = 0; i <= 12; i++) {
      try {
        const s = sample(old, name, clip.dur * i / 12, 1.37);
        check(old.bones.every(b => fields.every(f => Number.isFinite(s.P[b.id][f]))), `${key} v${e.v}.${name}: nonfinite pose`);
      } catch (err) { check(false, `${key} v${e.v}.${name}: ${err.message}`); break; }
    }
  }
}

console.log(`${Object.keys(rigs).length} rigs, ${clips} clips, ${samples} sampled poses; ${Object.keys(battleRigs).length} battle rigs compared; ${versionsBuilt} kept rig versions rebuilt.`);
for (const message of [...new Set(warnings)]) console.warn('ART REVIEW: ' + message);
for (const message of [...new Set(failures)]) console.error('FAIL: ' + message);
if (failures.length) process.exitCode = 1;
else console.log('Animation seams, boundaries, pivots, timing and viewer/battle parity passed.');
