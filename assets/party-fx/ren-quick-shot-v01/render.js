(function (root) {
  const clamp = (value, minimum = 0, maximum = 1) => Math.max(minimum, Math.min(maximum, value));
  const ease = (value) => {
    const unit = clamp(value);
    return unit * unit * (3 - 2 * unit);
  };
  const sampleKeys = (time, keyframes) => {
    for (let index = 1; index < keyframes.length; index += 1) {
      if (time < keyframes[index][0]) {
        const previous = keyframes[index - 1];
        const next = keyframes[index];
        return previous[1] + (next[1] - previous[1]) * ease((time - previous[0]) / (next[0] - previous[0]));
      }
    }
    return keyframes.at(-1)[1];
  };
  const sampleTrack = (time, track, start = 0) => {
    let remaining = time - start;
    if (remaining < 0) return -1;
    for (const exposure of track) {
      if (remaining < exposure.ms) return exposure.frame;
      remaining -= exposure.ms;
    }
    return -1;
  };
  const envelope = (time, start, rise, hold, end) => {
    if (time < start || time >= end) return 0;
    if (time < rise) return ease((time - start) / (rise - start));
    if (time < hold) return 1;
    return 1 - ease((time - hold) / (end - hold));
  };

  function state(time, metadata) {
    const t = clamp(time, 0, metadata.duration_ms);
    const fx = sampleTrack(t, metadata.effect_track, metadata.effect_start_ms);
    let effectX = metadata.scene.muzzle[0];
    let effectY = metadata.scene.muzzle[1];
    if (fx === 2) {
      effectX = sampleKeys(t, [[750, 250], [850, 104]]);
      effectY = sampleKeys(t, [[750, 138], [850, 150]]);
    } else if (fx >= 3) {
      effectX = sampleKeys(t, metadata.motion.target_x_keys);
      effectY = 150 + sampleKeys(t, metadata.motion.target_y_keys);
    }
    return {
      t,
      pose: Math.max(0, sampleTrack(t, metadata.actor_track)),
      fx,
      actorX: 280,
      targetX: Math.round(sampleKeys(t, metadata.motion.target_x_keys)),
      targetY: Math.round(sampleKeys(t, metadata.motion.target_y_keys)),
      effectX: Math.round(effectX),
      effectY: Math.round(effectY),
      muzzleLight: envelope(t, 655, 680, 730, 820),
      contactLight: envelope(t, 825, 850, 1030, 1270),
      phase: t < 300 ? "READY" : t < 620 ? "DRAW" : t < 750 ? "SNAP-FIRE" : t < 850 ? "PROJECTILE" : t < 1120 ? "CONTACT" : t < 1800 ? "TEMPO RESIDUE" : "RECOVERY",
    };
  }

  function create(makeCanvas, images, metadata) {
    const pixel = makeCanvas(384, 216);
    const light = makeCanvas(768, 432);
    const background = makeCanvas(384, 216);

    function sprite(context, image, size, frame, x, y, pivot) {
      context.drawImage(
        image,
        (frame % 4) * size,
        Math.floor(frame / 4) * size,
        size,
        size,
        Math.round(x - pivot[0]),
        Math.round(y - pivot[1]),
        size,
        size
      );
    }

    function glow(context, x, y, radius, alpha, color) {
      if (alpha <= 0) return;
      const gradient = context.createRadialGradient(x, y, 0, x, y, radius);
      gradient.addColorStop(0, color.replace("ALPHA", String(alpha)));
      gradient.addColorStop(0.42, color.replace("ALPHA", String(alpha * 0.28)));
      gradient.addColorStop(1, color.replace("ALPHA", "0"));
      context.fillStyle = gradient;
      context.fillRect(x - radius, y - radius, radius * 2, radius * 2);
    }

    function render(output, time, theme = "dark", pixelOnly = false) {
      const current = state(time, metadata);
      const p = pixel.getContext("2d");
      const l = light.getContext("2d");
      const b = background.getContext("2d");
      const o = output.getContext("2d");

      const pale = theme === "light";
      b.fillStyle = pale ? "#C8C4B5" : "#0D1821";
      b.fillRect(0, 0, 384, 216);
      b.fillStyle = pale ? "#B6B3A8" : "#12242C";
      b.fillRect(0, 128, 384, 88);
      b.fillStyle = pale ? "#9C9A91" : "#182F35";
      b.fillRect(8, 181, 368, 3);
      b.fillStyle = pale ? "#AAA79C" : "#102129";
      for (let x = 20; x < 380; x += 28) b.fillRect(x, 190 + ((x / 28) % 3), 15, 1);

      p.clearRect(0, 0, 384, 216);
      p.imageSmoothingEnabled = false;
      p.fillStyle = pale ? "#86847D" : "#071117";
      p.fillRect(current.targetX - 16, 180, 32, 3);
      p.fillRect(264, 180, 32, 3);
      p.drawImage(images.target, current.targetX - 32, 123 + current.targetY);
      sprite(p, images.actor, 96, current.pose, current.actorX, 180, [48, 86]);
      if (current.fx >= 0) sprite(p, images.fx, 128, current.fx, current.effectX, current.effectY, [64, 64]);

      l.clearRect(0, 0, 768, 432);
      l.save();
      l.scale(2, 2);
      glow(l, 250, 138, 17, current.muzzleLight * 0.52, "rgba(236,216,178,ALPHA)");
      glow(l, current.targetX, 150 + current.targetY, 33, current.contactLight * 0.34, "rgba(155,112,177,ALPHA)");
      l.restore();

      o.clearRect(0, 0, output.width, output.height);
      o.imageSmoothingEnabled = false;
      o.drawImage(background, 0, 0, output.width, output.height);
      if (!pixelOnly) {
        o.imageSmoothingEnabled = true;
        o.drawImage(light, 0, 0, output.width, output.height);
      }
      o.imageSmoothingEnabled = false;
      o.drawImage(pixel, 0, 0, output.width, output.height);
      if (!pixelOnly && (current.muzzleLight || current.contactLight)) {
        o.save();
        o.globalCompositeOperation = "screen";
        o.globalAlpha = 0.16;
        o.imageSmoothingEnabled = true;
        o.drawImage(light, 0, 0, output.width, output.height);
        o.restore();
      }
      if (!pixelOnly) {
        o.save();
        o.scale(output.width / 384, output.height / 216);
        o.fillStyle = pale ? "#302B31" : "#D2CAC1";
        o.font = "6px monospace";
        o.textAlign = "center";
        o.fillText("TARGET / PLACEHOLDER", 104, 206);
        o.fillText("REN / QUICK SHOT", 280, 206);
        o.restore();
      }
      return current;
    }
    return { render, state: (time) => state(time, metadata), pixelLayer: pixel, lightLayer: light };
  }

  class Playback {
    constructor(metadata) {
      this.metadata = metadata;
      this.reset();
    }
    reset() {
      this.time = 0;
      this.playing = false;
      this.history = [];
      this.armed = new Set(this.metadata.cues.map((cue) => cue.name));
    }
    replay() {
      this.reset();
      this.playing = true;
    }
    seek(time) {
      this.time = clamp(time, 0, this.metadata.duration_ms);
      this.armed = new Set(this.metadata.cues.filter((cue) => cue.ms > this.time).map((cue) => cue.name));
    }
    tick(milliseconds) {
      if (!this.playing) return [];
      const previous = this.time;
      this.time = clamp(previous + milliseconds, 0, this.metadata.duration_ms);
      const fired = [];
      for (const cue of this.metadata.cues) {
        if (cue.ms > previous && cue.ms <= this.time && this.armed.has(cue.name)) {
          this.armed.delete(cue.name);
          this.history.push(cue.name);
          fired.push(cue.name);
        }
      }
      if (this.time === this.metadata.duration_ms) this.playing = false;
      return fired;
    }
  }

  const api = { create, state, Playback };
  if (typeof module !== "undefined") module.exports = api;
  else root.RenQuickShot = api;
})(typeof window !== "undefined" ? window : globalThis);
