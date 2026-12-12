// Router402 — p5.js sketches in instance mode. window.RouterSketches.{wordmark,terminal,field}
(function () {
  // ── Animation 1 — dot-matrix "ROUTER 402" wordmark (native 1360x255) ──
  function wordmark(p) {
    const W = 1360, H = 255, T = "ROUTER 402";
    let g, lo, C, R, nf, gl = [], timer = 0;
    const cell = 7, dot = 4, thr = 0.35, edgePad = 28, maxG = 34;
    const life = [6, 14], len = [26, 160], thick = [2, 6];
    const gap = 34, strobe = [6, 12];
    const rndInt = (a, b) => p.floor(p.random(a, b + 1));
    const over = (a, b) => !(a.x + a.w < b.x || a.x > b.x + b.w || a.y + a.h < b.y || a.y > b.y + b.h);

    function build() {
      g.background(0);
      g.fill(255); g.noStroke();
      g.textAlign(p.CENTER, p.CENTER);
      g.textStyle(p.BOLD);
      g.textSize(118);
      g.text(T, W / 2, H / 2 + 6);
      lo.background(0);
      lo.image(g, 0, 0, C, R);
      lo.loadPixels();
      const w = g.textWidth(T), a = g.textAscent(), d = g.textDescent();
      nf = { x: W / 2 - w / 2 - gap, y: (H / 2 + 6) - a / 2 - gap, w: w + 2 * gap, h: a + d + 2 * gap };
    }
    function edgePoint() {
      const side = p.floor(p.random(4));
      if (side === 0) return { x: p.random(0, W - len[1]), y: p.random(0, edgePad) };
      if (side === 1) return { x: p.random(0, W - len[1]), y: p.random(H - edgePad, H - 1) };
      if (side === 2) return { x: p.random(0, edgePad), y: p.random(0, H) };
      return { x: p.random(W - edgePad, W - len[1]), y: p.random(0, H) };
    }
    function drawDots() {
      lo.loadPixels();
      p.noStroke(); p.fill(255);
      for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
        const v = lo.pixels[4 * (c + r * C)] / 255;
        if (v > thr) p.circle(c * cell + cell * 0.5, r * cell + cell * 0.5, dot);
      }
    }
    function strobeGlitch() {
      if (--timer > 0) { } else {
        gl = []; timer = rndInt(strobe[0], strobe[1]);
        const count = rndInt(p.floor(maxG * 0.45), maxG);
        for (let k = 0; k < count; k++) {
          for (let t = 0; t < 8; t++) {
            const pt = edgePoint();
            const w = p.random(len[0], len[1]);
            const h = p.random(thick[0], thick[1]);
            const r = { x: pt.x, y: pt.y, w, h };
            if (!over(r, nf)) { gl.push({ x: p.round(pt.x), y: p.round(pt.y), w: p.round(w), h: p.round(h), t: 0, life: rndInt(life[0], life[1]) }); break; }
          }
        }
      }
      for (let i = gl.length - 1; i >= 0; i--) if (++gl[i].t >= gl[i].life) gl.splice(i, 1);
    }
    function drawGlitchDots() {
      p.noStroke(); p.fill(255);
      const step = 6;
      for (const s of gl) {
        const pcs = 2 + p.floor(p.random(3));
        let x = s.x;
        for (let k = 0; k < pcs; k++) {
          const pw = s.w / pcs;
          if (p.random() < 0.25) { x += pw; continue; }
          for (let xx = x; xx < x + pw; xx += step) { if (p.random() < 0.15) continue; p.circle(p.round(xx), p.round(s.y), dot); }
          x += pw;
        }
      }
    }
    p.setup = function () {
      const cnv = p.createCanvas(W, H); p.pixelDensity(1); p.noSmooth();
      cnv.elt.style.width = '100%'; cnv.elt.style.height = 'auto'; cnv.elt.style.display = 'block';
      g = p.createGraphics(W, H); g.pixelDensity(1);
      C = p.floor(W / cell); R = p.floor(H / cell);
      lo = p.createGraphics(C, R); lo.pixelDensity(1);
      build();
      timer = rndInt(strobe[0], strobe[1]);
    };
    p.draw = function () { p.background(0); drawDots(); strobeGlitch(); drawGlitchDots(); };
  }

  // ── Animation 2 — terminal typewriter (native 420x260) ──
  function terminal(p) {
    const texts = ["<router>", "</>", "<402>"];
    let state = 0, textIndex = 0, charIndex = 0;
    const typeSpeed = 2, holdFrames = 50; let holdCounter = 0;
    function drawWindow(x, y, w, h) {
      p.noFill(); p.stroke(255); p.strokeWeight(6);
      p.rect(x, y, w, h, 8);
      p.line(x, y + 36, x + w, y + 36);
      p.strokeWeight(12);
      p.point(x + 14, y + 16); p.point(x + 32, y + 16); p.point(x + 50, y + 16);
    }
    p.setup = function () {
      const cnv = p.createCanvas(420, 260); p.pixelDensity(1);
      cnv.elt.style.width = '100%'; cnv.elt.style.height = 'auto'; cnv.elt.style.display = 'block';
      p.stroke(255); p.strokeWeight(6); p.strokeCap(p.ROUND); p.strokeJoin(p.ROUND);
      p.textFont("monospace"); p.textSize(36);
    };
    p.draw = function () {
      p.background(0);
      let cx = p.width / 2, cy = p.height / 2 + 5, w = 240, h = 150;
      p.push(); p.translate(cx, cy);
      drawWindow(-w / 2, -h / 2, w, h);
      if (p.frameCount % typeSpeed === 0) {
        if (state === 0) { charIndex++; if (charIndex >= texts[textIndex].length) { charIndex = texts[textIndex].length; state = 1; } }
        else if (state === 2) { charIndex--; if (charIndex <= 0) { charIndex = 0; textIndex = (textIndex + 1) % texts.length; state = 0; } }
      }
      if (state === 1) { holdCounter++; if (holdCounter > holdFrames) { holdCounter = 0; state = 2; } }
      let shown = texts[textIndex].slice(0, charIndex);
      p.noStroke(); p.fill(255);
      let tw = p.textWidth(shown);
      p.text(shown, -tw / 2, 30);
      if ((p.frameCount % 40) < 20) { p.rect(tw / 2 + 10, -10, 10, 44, 4); }
      p.pop();
    };
  }

  // ── Animation 3 — particle flow field (sized to container) ──
  function field(p, container) {
    let t = 0;
    const sz = () => ({ w: (container && container.clientWidth) || 800, h: (container && container.clientHeight) || 360 });
    function drawArm(side, ax, ay, ang, s) {
      p.push(); p.translate(ax, ay); p.rotate(ang); p.scale(-1, 1);
      if (side > 0) p.scale(-1, 1);
      p.scale(s); p.translate(-160, -160);
      for (let i = 5000; i--;) {
        let z = (i % 200) / 200; let pr = 1 / (0.3 + z);
        let x = p.round(160 + ((i / 200) | 0) - 72) * pr;
        let y = p.round(160 + 40 * p.sin(i / 50 + t)) * pr;
        p.point(x, y);
      }
      p.pop();
    }
    p.setup = function () {
      const d = sz(); const cnv = p.createCanvas(d.w, d.h); p.noSmooth();
      cnv.elt.style.width = '100%'; cnv.elt.style.height = '100%'; cnv.elt.style.display = 'block';
    };
    p.draw = function () {
      p.background(0); p.stroke(150, 165, 255);
      let s = p.min(p.width, p.height) / 320;
      t += 0.03;
      drawArm(-1, p.width * 0.30, p.height * 0.48, +p.PI / 2, s);
      drawArm(+1, p.width * 0.70, p.height * 0.48, -p.PI / 2, s);
    };
    p.windowResized = function () { const d = sz(); p.resizeCanvas(d.w, d.h); p.noSmooth(); };
  }

  window.RouterSketches = { wordmark, terminal, field };
})();
