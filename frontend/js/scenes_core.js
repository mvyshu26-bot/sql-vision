/* SQL VISION — Three.js Scene Core & Shared 3D Builders */
(function () {
  const PALETTE = {
    bg: 0x070d1b,
    gridMain: 0x1e3a5f,
    gridSub: 0x10203a,
    cyan: 0x22d3ee,
    indigo: 0x6366f1,
    violet: 0x8b5cf6,
    emerald: 0x10b981,
    amber: 0xf59e0b,
    rose: 0xf43f5e,
    slate: 0x334155,
    slateLight: 0x64748b,
    white: 0xf8fafc,
  };

  function makeLabel(text, opts = {}) {
    const fontSize = opts.fontSize || 34;
    const paddingX = opts.paddingX || 22;
    const paddingY = opts.paddingY || 12;
    const bg = opts.bg || "rgba(10, 18, 38, 0.88)";
    const border = opts.border || "rgba(34, 211, 238, 0.65)";
    const color = opts.color || "#f8fafc";
    const scale = opts.scale || 1.0;

    const canvas = document.createElement("canvas");
    const ctx = canvas.getContext("2d");
    const font = `${opts.weight || 700} ${fontSize}px 'Inter', 'Segoe UI', sans-serif`;
    ctx.font = font;
    const metrics = ctx.measureText(text);
    const w = Math.ceil(metrics.width + paddingX * 2);
    const h = Math.ceil(fontSize + paddingY * 2);
    canvas.width = w;
    canvas.height = h;

    // Rounded pill
    const r = Math.min(18, h / 2);
    ctx.beginPath();
    ctx.moveTo(r, 2);
    ctx.arcTo(w - 2, 2, w - 2, h - 2, r);
    ctx.arcTo(w - 2, h - 2, 2, h - 2, r);
    ctx.arcTo(2, h - 2, 2, 2, r);
    ctx.arcTo(2, 2, w - 2, 2, r);
    ctx.closePath();
    ctx.fillStyle = bg;
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = border;
    ctx.stroke();

    ctx.font = font;
    ctx.fillStyle = color;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(text, w / 2, h / 2 + 1);

    const tex = new THREE.CanvasTexture(canvas);
    tex.minFilter = THREE.LinearFilter;
    const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false });
    const sprite = new THREE.Sprite(mat);
    const aspect = w / h;
    sprite.scale.set(0.68 * aspect * scale, 0.68 * scale, 1);
    sprite.renderOrder = 10;
    return sprite;
  }

  function makeBox(w, h, d, color, opts = {}) {
    const geo = new THREE.BoxGeometry(w, h, d);
    const mat = new THREE.MeshStandardMaterial({
      color,
      roughness: opts.roughness ?? 0.32,
      metalness: opts.metalness ?? 0.35,
      emissive: opts.emissive ?? color,
      emissiveIntensity: opts.emissiveIntensity ?? 0.14,
      transparent: !!opts.transparent,
      opacity: opts.opacity ?? 1,
    });
    const mesh = new THREE.Mesh(geo, mat);
    mesh.castShadow = false;
    mesh.receiveShadow = false;
    if (opts.edges !== false) {
      const edgeGeo = new THREE.EdgesGeometry(geo);
      const edgeMat = new THREE.LineBasicMaterial({
        color: opts.edgeColor ?? 0xffffff,
        transparent: true,
        opacity: opts.edgeOpacity ?? 0.18,
      });
      mesh.add(new THREE.LineSegments(edgeGeo, edgeMat));
    }
    return mesh;
  }

  function makeCylinder(rt, rb, h, color, opts = {}) {
    const geo = new THREE.CylinderGeometry(rt, rb, h, opts.segments || 32);
    const mat = new THREE.MeshStandardMaterial({
      color,
      roughness: opts.roughness ?? 0.3,
      metalness: opts.metalness ?? 0.45,
      emissive: opts.emissive ?? color,
      emissiveIntensity: opts.emissiveIntensity ?? 0.15,
      transparent: !!opts.transparent,
      opacity: opts.opacity ?? 1,
    });
    return new THREE.Mesh(geo, mat);
  }

  function makeSphere(r, color, opts = {}) {
    const geo = new THREE.SphereGeometry(r, 24, 24);
    const mat = new THREE.MeshStandardMaterial({
      color,
      roughness: opts.roughness ?? 0.2,
      metalness: opts.metalness ?? 0.4,
      emissive: opts.emissive ?? color,
      emissiveIntensity: opts.emissiveIntensity ?? 0.35,
      transparent: !!opts.transparent,
      opacity: opts.opacity ?? 1,
    });
    return new THREE.Mesh(geo, mat);
  }

  function makeCurveTube(p1, p2, archHeight, color, radius = 0.05) {
    const mid = new THREE.Vector3(
      (p1.x + p2.x) / 2,
      Math.max(p1.y, p2.y) + archHeight,
      (p1.z + p2.z) / 2
    );
    const curve = new THREE.QuadraticBezierCurve3(p1, mid, p2);
    const geo = new THREE.TubeGeometry(curve, 28, radius, 8, false);
    const mat = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0.78 });
    return { mesh: new THREE.Mesh(geo, mat), curve };
  }

  function lerp(a, b, t) {
    return a + (b - a) * t;
  }

  function lerpVec(vec, x, y, z, t) {
    vec.x = lerp(vec.x, x, t);
    vec.y = lerp(vec.y, y, t);
    vec.z = lerp(vec.z, z, t);
  }

  const registry = {};
  function registerScene(sceneType, builder) {
    registry[sceneType] = builder;
  }

  class SceneManager {
    constructor(container, options = {}) {
      this.container = container;
      this.options = options;
      this.rafId = null;
      this.playing = true;
      this.step = 0;
      this.mode = options.defaultMode || null;
      this.time = 0;
      this.lastTs = performance.now();
      this.custom = null;
      this.defaultCamPos = new THREE.Vector3(8.5, 6.2, 10.5);
      this.defaultTarget = new THREE.Vector3(0, 0.8, 0);

      const width = Math.max(container.clientWidth || 640, 200);
      const height = Math.max(container.clientHeight || 400, 200);

      this.scene = new THREE.Scene();
      if (!options.transparentBg) {
        this.scene.background = new THREE.Color(PALETTE.bg);
        this.scene.fog = new THREE.FogExp2(PALETTE.bg, 0.022);
      }

      this.camera = new THREE.PerspectiveCamera(44, width / height, 0.1, 120);
      this.camera.position.copy(this.defaultCamPos);

      this.renderer = new THREE.WebGLRenderer({
        antialias: true,
        alpha: !!options.transparentBg,
        powerPreference: "high-performance",
      });
      this.renderer.setSize(width, height);
      this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      container.innerHTML = "";
      container.appendChild(this.renderer.domElement);

      if (THREE.OrbitControls && !options.disableControls) {
        this.controls = new THREE.OrbitControls(this.camera, this.renderer.domElement);
        this.controls.enableDamping = true;
        this.controls.dampingFactor = 0.06;
        this.controls.maxDistance = 30;
        this.controls.minDistance = 4;
        this.controls.maxPolarAngle = Math.PI * 0.49;
        this.controls.target.copy(this.defaultTarget);
      }

      this._setupLights();
      if (!options.noGrid) {
        const grid = new THREE.GridHelper(28, 28, PALETTE.gridMain, PALETTE.gridSub);
        grid.position.y = -0.02;
        this.scene.add(grid);
      }

      this.root = new THREE.Group();
      this.scene.add(this.root);

      this._resizeObs = new ResizeObserver(() => this.resize());
      this._resizeObs.observe(container);
    }

    _setupLights() {
      const hemi = new THREE.HemisphereLight(0x93c5fd, 0x0f172a, 0.95);
      hemi.position.set(0, 14, 0);
      this.scene.add(hemi);

      const dir = new THREE.DirectionalLight(0xffffff, 1.05);
      dir.position.set(8, 12, 9);
      this.scene.add(dir);

      const rim = new THREE.PointLight(PALETTE.cyan, 1.2, 28);
      rim.position.set(-7, 5, -6);
      this.scene.add(rim);

      const accent = new THREE.PointLight(PALETTE.indigo, 0.9, 26);
      accent.position.set(8, 3, -7);
      this.scene.add(accent);
    }

    load(sceneType) {
      while (this.root.children.length) {
        this.root.remove(this.root.children[0]);
      }
      const builder = registry[sceneType] || registry.intro_sql;
      this.custom = builder(this.root, this);
      if (this.custom && this.custom.camPos) {
        this.defaultCamPos.set(...this.custom.camPos);
      } else {
        this.defaultCamPos.set(8.5, 6.2, 10.5);
      }
      if (this.custom && this.custom.target) {
        this.defaultTarget.set(...this.custom.target);
      } else {
        this.defaultTarget.set(0, 0.8, 0);
      }
      this.resetCamera();
      this.setStep(0);
      if (this.custom && this.custom.modes && this.custom.modes.length) {
        this.mode = this.custom.modes[0].id;
      } else {
        this.mode = null;
      }
      this.start();
      return this.custom && this.custom.modes ? this.custom.modes : [];
    }

    setStep(stepIndex) {
      this.step = stepIndex;
      if (this.custom && typeof this.custom.onStep === "function") {
        this.custom.onStep(stepIndex);
      }
    }

    setMode(modeId) {
      this.mode = modeId;
      if (this.custom && typeof this.custom.onMode === "function") {
        this.custom.onMode(modeId);
      }
    }

    setPlaying(playing) {
      this.playing = playing;
    }

    resetCamera() {
      this.camera.position.copy(this.defaultCamPos);
      if (this.controls) {
        this.controls.target.copy(this.defaultTarget);
        this.controls.update();
      } else {
        this.camera.lookAt(this.defaultTarget);
      }
    }

    resize() {
      if (!this.container || !this.renderer) return;
      const w = Math.max(this.container.clientWidth || 1, 1);
      const h = Math.max(this.container.clientHeight || 1, 1);
      this.camera.aspect = w / h;
      this.camera.updateProjectionMatrix();
      this.renderer.setSize(w, h);
    }

    start() {
      if (this.rafId !== null) return;
      this.lastTs = performance.now();
      const loop = (ts) => {
        this.rafId = requestAnimationFrame(loop);
        const dt = Math.min((ts - this.lastTs) / 1000, 0.05);
        this.lastTs = ts;
        if (this.playing) this.time += dt;
        if (this.custom && typeof this.custom.update === "function") {
          this.custom.update(this.time, dt, this.step, this.mode);
        }
        if (this.controls) this.controls.update();
        this.renderer.render(this.scene, this.camera);
      };
      this.rafId = requestAnimationFrame(loop);
    }

    dispose() {
      if (this.rafId !== null) {
        cancelAnimationFrame(this.rafId);
        this.rafId = null;
      }
      if (this._resizeObs) this._resizeObs.disconnect();
      if (this.controls) this.controls.dispose();
      this.scene.traverse((obj) => {
        if (obj.geometry) obj.geometry.dispose();
        if (obj.material) {
          if (Array.isArray(obj.material)) {
            obj.material.forEach((m) => {
              if (m.map) m.map.dispose();
              m.dispose();
            });
          } else {
            if (obj.material.map) obj.material.map.dispose();
            obj.material.dispose();
          }
        }
      });
      if (this.renderer) this.renderer.dispose();
    }
  }

  // Ambient hero scene for the Login / Register screen
  registerScene("auth_hero", (root, mgr) => {
    const group = new THREE.Group();
    root.add(group);

    // Central stacked relational cylinder core
    const colors = [PALETTE.cyan, PALETTE.indigo, PALETTE.violet, PALETTE.emerald];
    const disks = [];
    for (let i = 0; i < 4; i++) {
      const disk = makeCylinder(1.7 - i * 0.08, 1.7 - i * 0.08, 0.45, colors[i], {
        emissiveIntensity: 0.25,
        transparent: true,
        opacity: 0.88,
      });
      disk.position.y = -0.8 + i * 0.8;
      group.add(disk);
      disks.push(disk);
    }

    // Orbiting mini table cubes
    const nodes = [];
    for (let i = 0; i < 12; i++) {
      const node = makeBox(0.42, 0.28, 0.42, colors[i % colors.length], {
        emissiveIntensity: 0.45,
        edgeOpacity: 0.5,
      });
      group.add(node);
      nodes.push({ mesh: node, angle: (i / 12) * Math.PI * 2, radius: 3.1 + (i % 2) * 0.9, y: -1.1 + (i % 4) * 0.85, speed: 0.35 + (i % 3) * 0.12 });
    }

    // Rotating wireframe ring
    const ringGeo = new THREE.TorusGeometry(3.6, 0.025, 16, 80);
    const ringMat = new THREE.MeshBasicMaterial({ color: PALETTE.cyan, transparent: true, opacity: 0.35 });
    const ring = new THREE.Mesh(ringGeo, ringMat);
    ring.rotation.x = Math.PI * 0.42;
    group.add(ring);

    const ring2 = new THREE.Mesh(
      new THREE.TorusGeometry(2.6, 0.02, 16, 80),
      new THREE.MeshBasicMaterial({ color: PALETTE.indigo, transparent: true, opacity: 0.3 })
    );
    ring2.rotation.x = -Math.PI * 0.3;
    group.add(ring2);

    return {
      camPos: [0, 2.2, 9.5],
      target: [0, 0.4, 0],
      update(t) {
        group.rotation.y = t * 0.14;
        disks.forEach((d, i) => {
          d.position.y = -0.7 + i * 0.78 + Math.sin(t * 1.4 + i) * 0.12;
        });
        nodes.forEach((n) => {
          const a = n.angle + t * n.speed;
          n.mesh.position.set(Math.cos(a) * n.radius, n.y + Math.sin(t * 2 + n.angle) * 0.25, Math.sin(a) * n.radius);
          n.mesh.rotation.y = -a;
          n.mesh.rotation.x = Math.sin(t + n.angle) * 0.3;
        });
        ring.rotation.z = t * 0.2;
        ring2.rotation.z = -t * 0.25;
      },
    };
  });

  window.SQLVision3D = {
    PALETTE,
    makeLabel,
    makeBox,
    makeCylinder,
    makeSphere,
    makeCurveTube,
    lerp,
    lerpVec,
    registerScene,
    SceneManager,
  };
})();
