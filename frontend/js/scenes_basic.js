/* SQL VISION — Bespoke Interactive 3D Scenes for Topics 1–10 */
(function () {
  const { PALETTE, makeLabel, makeBox, makeCylinder, makeSphere, makeCurveTube, lerp, lerpVec, registerScene } = window.SQLVision3D;

  // Topic 1: Introduction to SQL (Client -> Parser -> Storage -> Result pipeline)
  registerScene("intro_sql", () => {
    const group = new THREE.Group();
    const stages = [
      { x: -5.2, label: "CLIENT APP", sub: "SELECT * FROM ...", color: PALETTE.cyan, h: 1.5 },
      { x: -1.7, label: "SQL PARSER", sub: "Plan & Optimize", color: PALETTE.indigo, h: 1.8 },
      { x: 1.8, label: "DB ENGINE", sub: "Table Storage", color: PALETTE.violet, h: 2.2 },
      { x: 5.2, label: "RESULT SET", sub: "Rows & Columns", color: PALETTE.emerald, h: 1.5 },
    ];
    const stageMeshes = [];
    stages.forEach((s) => {
      const box = s.label === "DB ENGINE"
        ? makeCylinder(1.0, 1.0, s.h, s.color, { emissiveIntensity: 0.25 })
        : makeBox(1.85, s.h, 1.85, s.color, { emissiveIntensity: 0.22 });
      box.position.set(s.x, s.h / 2 + 0.1, 0);
      group.add(box);
      const lbl = makeLabel(s.label, { border: "#38bdf8", scale: 0.85 });
      lbl.position.set(s.x, s.h + 1.1, 0);
      group.add(lbl);
      const sub = makeLabel(s.sub, { fontSize: 24, bg: "rgba(15,23,42,0.75)", border: "rgba(148,163,184,0.35)", scale: 0.65 });
      sub.position.set(s.x, s.h + 0.55, 0);
      group.add(sub);
      stageMeshes.push(box);
    });

    const pipe = new THREE.Mesh(
      new THREE.CylinderGeometry(0.12, 0.12, 10.6, 16),
      new THREE.MeshBasicMaterial({ color: PALETTE.cyan, transparent: true, opacity: 0.28 })
    );
    pipe.rotation.z = Math.PI / 2;
    pipe.position.y = 0.9;
    group.add(pipe);

    const packets = [];
    for (let i = 0; i < 6; i++) {
      const p = makeSphere(0.22, i % 2 === 0 ? PALETTE.cyan : PALETTE.emerald, { emissiveIntensity: 0.8 });
      group.add(p);
      packets.push({ mesh: p, offset: i / 6 });
    }

    const r = arguments[0];
    r.add(group);
    return {
      camPos: [0, 5.2, 13.5],
      target: [0, 1.3, 0],
      update(t, _dt, step) {
        const highlightX = stages[Math.min(step, 3)].x;
        stageMeshes.forEach((m, i) => {
          const active = i === step;
          m.material.emissiveIntensity = active ? 0.65 + Math.sin(t * 5) * 0.15 : 0.14;
          const targetY = (stages[i].h / 2 + 0.1) + (active ? 0.35 : 0);
          m.position.y = lerp(m.position.y, targetY, 0.08);
        });
        packets.forEach((p) => {
          const u = (t * 0.28 + p.offset) % 1;
          const maxX = step === 0 ? -1.7 : step === 1 ? 1.8 : 5.2;
          p.mesh.position.set(lerp(-5.2, maxX, u), 0.9 + Math.sin(u * Math.PI * 4) * 0.18, Math.cos(u * Math.PI * 4) * 0.22);
        });
        group.rotation.y = Math.sin(t * 0.2) * 0.08 + (highlightX * -0.015);
      },
    };
  });

  // Topic 2: Database and Tables (vault + 3 structured 3D tables)
  registerScene("database_tables", (root) => {
    const tables = [
      { name: "employees", x: -3.6, color: PALETTE.cyan, cols: ["id", "name", "dept", "sal"], rows: 4 },
      { name: "departments", x: 0.4, color: PALETTE.indigo, cols: ["id", "dept", "city"], rows: 3 },
      { name: "orders", x: 4.1, color: PALETTE.emerald, cols: ["id", "cust", "amt"], rows: 4 },
    ];
    const tableGroups = [];
    tables.forEach((tb) => {
      const tg = new THREE.Group();
      tg.position.set(tb.x, 0, 0);
      const colW = 0.72;
      const startX = -((tb.cols.length - 1) * colW) / 2;

      const lbl = makeLabel(tb.name.toUpperCase(), { border: "#22d3ee", scale: 0.8 });
      lbl.position.set(0, tb.rows * 0.52 + 0.9, 0);
      tg.add(lbl);

      const headerRow = [];
      tb.cols.forEach((c, ci) => {
        const cell = makeBox(0.64, 0.36, 0.64, tb.color, { emissiveIntensity: 0.45 });
        cell.position.set(startX + ci * colW, tb.rows * 0.52 + 0.2, 0);
        tg.add(cell);
        headerRow.push(cell);
      });

      const bodyRows = [];
      for (let r = 0; r < tb.rows; r++) {
        const rowCells = [];
        tb.cols.forEach((_c, ci) => {
          const cell = makeBox(0.62, 0.32, 0.62, PALETTE.slate, { emissive: tb.color, emissiveIntensity: 0.1 });
          cell.position.set(startX + ci * colW, 0.25 + r * 0.48, 0);
          tg.add(cell);
          rowCells.push(cell);
        });
        bodyRows.push(rowCells);
      }
      root.add(tg);
      tableGroups.push({ tg, headerRow, bodyRows, color: tb.color, baseX: tb.x });
    });

    // Translucent vault shell representing the Database container
    const vault = makeBox(11.6, 3.9, 3.4, PALETTE.indigo, {
      transparent: true,
      opacity: 0.06,
      edges: true,
      edgeColor: PALETTE.cyan,
      edgeOpacity: 0.4,
    });
    vault.position.set(0.25, 1.95, 0);
    root.add(vault);
    const dbLbl = makeLabel("DATABASE: sql_vision", { border: "#818cf8", scale: 0.9 });
    dbLbl.position.set(0.25, 4.3, 0);
    root.add(dbLbl);

    // Relational link tubes
    const link1 = makeCurveTube(new THREE.Vector3(-2.5, 1.2, 0), new THREE.Vector3(-0.3, 1.2, 0), 0.7, PALETTE.amber, 0.045);
    const link2 = makeCurveTube(new THREE.Vector3(1.1, 1.2, 0), new THREE.Vector3(3.1, 1.2, 0), 0.7, PALETTE.emerald, 0.045);
    root.add(link1.mesh, link2.mesh);

    return {
      camPos: [0.5, 5.2, 13.0],
      target: [0.25, 1.7, 0],
      update(t, _dt, step) {
        vault.material.opacity = step === 0 ? 0.12 + Math.sin(t * 2) * 0.03 : 0.04;
        link1.mesh.visible = step >= 3;
        link2.mesh.visible = step >= 3;
        tableGroups.forEach((tg) => {
          tg.headerRow.forEach((h) => {
            h.material.emissiveIntensity = step === 1 ? 0.8 + Math.sin(t * 5) * 0.2 : 0.35;
          });
          tg.bodyRows.forEach((row, ri) => {
            const wave = step === 2 ? Math.sin(t * 4 - ri) * 0.15 : 0;
            row.forEach((cell) => {
              cell.position.z = lerp(cell.position.z, wave, 0.12);
              cell.material.emissiveIntensity = step === 2 ? 0.4 : 0.08;
            });
          });
        });
      },
    };
  });

  // Topic 3: SQL Data Types (typed glowing containers)
  registerScene("data_types", (root) => {
    const types = [
      { label: "INT", val: "101", x: -4.5, color: PALETTE.cyan, shape: "cube" },
      { label: "DECIMAL(10,2)", val: "95000.50", x: -1.5, color: PALETTE.emerald, shape: "cyl" },
      { label: "VARCHAR(100)", val: "'Aarav'", x: 1.5, color: PALETTE.indigo, shape: "bar" },
      { label: "DATE / BOOL", val: "2024-02-05", x: 4.5, color: PALETTE.amber, shape: "oct" },
    ];
    const items = [];
    types.forEach((tp) => {
      const ped = makeCylinder(0.95, 1.05, 0.35, PALETTE.slate, { emissive: tp.color, emissiveIntensity: 0.12 });
      ped.position.set(tp.x, 0.18, 0);
      root.add(ped);

      let mesh;
      if (tp.shape === "cube") mesh = makeBox(1.1, 1.1, 1.1, tp.color, { emissiveIntensity: 0.4 });
      else if (tp.shape === "cyl") mesh = makeCylinder(0.65, 0.65, 1.35, tp.color, { emissiveIntensity: 0.4 });
      else if (tp.shape === "bar") mesh = makeBox(1.7, 0.68, 0.72, tp.color, { emissiveIntensity: 0.4 });
      else mesh = new THREE.Mesh(new THREE.OctahedronGeometry(0.82), new THREE.MeshStandardMaterial({ color: tp.color, emissive: tp.color, emissiveIntensity: 0.4, metalness: 0.45, roughness: 0.25 }));

      mesh.position.set(tp.x, 1.5, 0);
      root.add(mesh);

      const lbl = makeLabel(tp.label, { border: "#38bdf8", scale: 0.76 });
      lbl.position.set(tp.x, 3.05, 0);
      root.add(lbl);

      const valLbl = makeLabel(tp.val, { fontSize: 24, bg: "rgba(15,23,42,0.8)", border: "rgba(255,255,255,0.25)", scale: 0.66 });
      valLbl.position.set(tp.x, 2.52, 0);
      root.add(valLbl);
      items.push({ mesh, ped });
    });

    return {
      camPos: [0, 4.6, 12.2],
      target: [0, 1.5, 0],
      update(t, _dt, step) {
        items.forEach((it, i) => {
          const active = i === step;
          it.mesh.rotation.y = t * (active ? 1.4 : 0.45) + i;
          it.mesh.position.y = lerp(it.mesh.position.y, active ? 1.85 + Math.sin(t * 3) * 0.14 : 1.35 + Math.sin(t * 1.5 + i) * 0.08, 0.08);
          it.mesh.scale.setScalar(lerp(it.mesh.scale.x, active ? 1.2 : 0.96, 0.08));
          it.mesh.material.emissiveIntensity = active ? 0.7 : 0.2;
        });
      },
    };
  });

  // Topic 4: SELECT Statement (selected column beams rise out of table)
  registerScene("select_statement", (root) => {
    const cols = ["emp_id", "full_name", "dept_id", "job_title", "salary", "email"];
    const selected = [false, true, false, true, true, false];
    const colGroups = [];
    cols.forEach((name, ci) => {
      const cg = new THREE.Group();
      const x = (ci - 2.5) * 1.7;
      for (let r = 0; r < 5; r++) {
        const z = (r - 2) * 0.92;
        const c = makeBox(1.32, 0.36, 0.72, selected[ci] ? PALETTE.cyan : PALETTE.slate, {
          emissiveIntensity: selected[ci] ? 0.35 : 0.05,
        });
        c.position.set(x, 0.22, z);
        cg.add(c);
      }
      const lbl = makeLabel(name, {
        fontSize: 26,
        border: selected[ci] ? "#22d3ee" : "rgba(148,163,184,0.35)",
        color: selected[ci] ? "#ecfeff" : "#94a3b8",
        scale: 0.7,
      });
      lbl.position.set(x, 0.95, 2.3);
      cg.add(lbl);
      root.add(cg);
      colGroups.push({ cg, isSel: selected[ci], x });
    });

    const banner = makeLabel("SELECT full_name, job_title, salary", { border: "#22d3ee", scale: 0.95 });
    banner.position.set(0, 3.8, 0);
    root.add(banner);

    return {
      camPos: [0, 6.2, 11.5],
      target: [0, 1.3, 0],
      update(t, _dt, step) {
        colGroups.forEach((cg, ci) => {
          const raise = step >= 1 && cg.isSel ? 1.55 + Math.sin(t * 2.5 + ci) * 0.08 : 0;
          const fade = step >= 3 && !cg.isSel ? -0.4 : 0;
          cg.cg.position.y = lerp(cg.cg.position.y, raise + fade, 0.08);
          cg.cg.children.forEach((child) => {
            if (child.isMesh) {
              child.material.emissiveIntensity = step >= 1 && cg.isSel ? 0.55 : 0.06;
              child.material.transparent = true;
              child.material.opacity = lerp(child.material.opacity, step >= 3 && !cg.isSel ? 0.28 : 1, 0.08);
            }
          });
        });
      },
    };
  });

  // Topic 5: WHERE Clause (glowing filter gate accepting/rejecting rows)
  registerScene("where_clause", (root) => {
    const gate = new THREE.Mesh(
      new THREE.BoxGeometry(0.18, 3.6, 6.8),
      new THREE.MeshBasicMaterial({ color: PALETTE.cyan, transparent: true, opacity: 0.22 })
    );
    gate.position.set(0, 1.8, 0);
    root.add(gate);
    const frame = new THREE.LineSegments(
      new THREE.EdgesGeometry(new THREE.BoxGeometry(0.2, 3.65, 6.85)),
      new THREE.LineBasicMaterial({ color: PALETTE.cyan })
    );
    frame.position.copy(gate.position);
    root.add(frame);
    const gateLbl = makeLabel("WHERE salary >= 100k", { border: "#22d3ee", scale: 0.9 });
    gateLbl.position.set(0, 4.15, 0);
    root.add(gateLbl);

    const rows = [
      { name: "Aarav 145k", pass: true, z: -2.2 },
      { name: "Rohan 88k", pass: false, z: -1.1 },
      { name: "Ananya 138k", pass: true, z: 0 },
      { name: "Vikram 76k", pass: false, z: 1.1 },
      { name: "Sneha 118k", pass: true, z: 2.2 },
    ];
    const rowMeshes = rows.map((r) => {
      const m = makeBox(1.8, 0.52, 0.72, PALETTE.indigo, { emissiveIntensity: 0.25 });
      m.position.set(-4.5, 1.2, r.z);
      root.add(m);
      const lbl = makeLabel(r.name, { fontSize: 22, bg: "rgba(15,23,42,0.85)", border: "rgba(255,255,255,0.25)", scale: 0.56 });
      lbl.position.set(0, 0.62, 0);
      m.add(lbl);
      return { mesh: m, pass: r.pass, z: r.z };
    });

    return {
      camPos: [3.2, 5.5, 11.2],
      target: [0, 1.4, 0],
      update(t, _dt, step) {
        rowMeshes.forEach((rm, i) => {
          let tx = -4.2, ty = 1.2, op = 1;
          if (step === 1) tx = -0.9 + Math.sin(t * 2 + i) * 0.15;
          else if (step === 2) {
            tx = rm.pass ? 2.4 : -2.2;
            ty = rm.pass ? 1.5 : 0.25;
            op = rm.pass ? 1 : 0.35;
          } else if (step >= 3) {
            tx = rm.pass ? 4.4 : -3.4;
            ty = rm.pass ? 1.65 : 0.15;
            op = rm.pass ? 1 : 0.2;
          }
          lerpVec(rm.mesh.position, tx, ty, rm.z, 0.06);
          const col = step >= 1 ? (rm.pass ? PALETTE.emerald : PALETTE.rose) : PALETTE.indigo;
          rm.mesh.material.color.setHex(col);
          rm.mesh.material.emissive.setHex(col);
          rm.mesh.material.transparent = true;
          rm.mesh.material.opacity = lerp(rm.mesh.material.opacity, op, 0.08);
        });
      },
    };
  });

  // Topic 6: ORDER BY (bars physically animate to sorted order)
  registerScene("order_by", (root) => {
    const data = [
      { name: "Divya", val: 64 },
      { name: "Aarav", val: 145 },
      { name: "Vikram", val: 76 },
      { name: "Ananya", val: 138 },
      { name: "Rohan", val: 88 },
      { name: "Sneha", val: 118 },
      { name: "Kabir", val: 125 },
    ];
    let currentDir = "DESC";
    const bars = data.map((d, idx) => {
      const h = d.val / 32;
      const mesh = makeBox(0.95, h, 0.95, PALETTE.cyan, { emissiveIntensity: 0.25 });
      mesh.position.set((idx - 3) * 1.45, h / 2, 0);
      root.add(mesh);
      const lbl = makeLabel(`${d.name} ${d.val}k`, { fontSize: 22, border: "#22d3ee", scale: 0.56 });
      lbl.position.set(0, h / 2 + 0.55, 0);
      mesh.add(lbl);
      return { ...d, origIdx: idx, mesh, h };
    });

    const titleLbl = makeLabel("ORDER BY salary DESC", { border: "#f59e0b", scale: 0.9 });
    titleLbl.position.set(0, 5.8, 0);
    root.add(titleLbl);

    return {
      camPos: [0, 5.4, 12.2],
      target: [0, 2.2, 0],
      modes: [
        { id: "DESC", label: "DESC (High → Low)" },
        { id: "ASC", label: "ASC (Low → High)" },
      ],
      onMode(modeId) {
        currentDir = modeId;
      },
      update(t, _dt, step, mode) {
        const dir = mode || currentDir;
        const sorted = [...bars].sort((a, b) => (dir === "ASC" ? a.val - b.val : b.val - a.val));
        bars.forEach((b) => {
          const targetIdx = step >= 1 ? sorted.indexOf(b) : b.origIdx;
          const tx = (targetIdx - 3) * 1.45;
          b.mesh.position.x = lerp(b.mesh.position.x, tx, 0.08);
          const colorHex = step >= 1 ? (targetIdx < 2 ? PALETTE.emerald : targetIdx > 4 ? PALETTE.indigo : PALETTE.cyan) : PALETTE.slateLight;
          b.mesh.material.color.setHex(colorHex);
          b.mesh.material.emissive.setHex(colorHex);
          b.mesh.material.emissiveIntensity = 0.25 + Math.sin(t * 2 + targetIdx) * 0.06;
        });
      },
    };
  });

  // Topic 7: DISTINCT (duplicate cubes merge into unique spheres)
  registerScene("distinct", (root) => {
    const groups = [
      { label: "Bengaluru", color: PALETTE.cyan, z: -2.0, count: 3 },
      { label: "Mumbai", color: PALETTE.indigo, z: 0, count: 3 },
      { label: "Hyderabad", color: PALETTE.emerald, z: 2.0, count: 2 },
    ];
    const items = [];
    groups.forEach((g) => {
      for (let i = 0; i < g.count; i++) {
        const cube = makeBox(0.76, 0.76, 0.76, g.color, { emissiveIntensity: 0.3 });
        const startX = -3.8 + i * 1.5;
        cube.position.set(startX, 1.0, g.z);
        root.add(cube);
        items.push({ mesh: cube, startX, z: g.z, color: g.color, primary: i === 0 });
      }
      const sphere = makeSphere(0.68, g.color, { emissiveIntensity: 0.65 });
      sphere.position.set(3.2, 1.0, g.z);
      sphere.scale.setScalar(0.01);
      root.add(sphere);
      const lbl = makeLabel(g.label, { fontSize: 26, border: "#22d3ee", scale: 0.7 });
      lbl.position.set(4.9, 1.0, g.z);
      root.add(lbl);
      items.push({ isResult: true, mesh: sphere, z: g.z });
    });

    const title = makeLabel("SELECT DISTINCT city", { border: "#22d3ee", scale: 0.92 });
    title.position.set(0, 3.8, 0);
    root.add(title);

    return {
      camPos: [0.6, 5.2, 11.4],
      target: [0.6, 1.0, 0],
      update(t, _dt, step) {
        items.forEach((it, idx) => {
          if (it.isResult) {
            const s = step >= 2 ? 1 + Math.sin(t * 2.5 + idx) * 0.06 : 0.01;
            it.mesh.scale.setScalar(lerp(it.mesh.scale.x, s, 0.09));
          } else {
            const tx = step >= 2 ? 3.2 : step === 1 ? -0.4 : it.startX;
            const sc = step >= 3 ? 0.01 : step === 2 && !it.primary ? 0.15 : 1;
            it.mesh.position.x = lerp(it.mesh.position.x, tx, 0.07);
            it.mesh.scale.setScalar(lerp(it.mesh.scale.x, sc, 0.08));
            it.mesh.rotation.y = t * 0.7 + idx;
          }
        });
      },
    };
  });

  // Topic 8: Aggregate Functions (many blocks funnel into KPI pillars)
  registerScene("aggregate_functions", (root) => {
    const funnel = new THREE.Mesh(
      new THREE.ConeGeometry(2.6, 2.0, 28, 1, true),
      new THREE.MeshStandardMaterial({ color: PALETTE.indigo, emissive: PALETTE.indigo, emissiveIntensity: 0.2, transparent: true, opacity: 0.35, side: THREE.DoubleSide })
    );
    funnel.rotation.x = Math.PI;
    funnel.position.set(0, 2.5, 0);
    root.add(funnel);

    const kpis = [
      { label: "COUNT(*)", val: "15", x: -3.6, h: 1.5, color: PALETTE.cyan },
      { label: "SUM", val: "1.44M", x: -1.8, h: 2.6, color: PALETTE.indigo },
      { label: "AVG", val: "96.2k", x: 0, h: 2.0, color: PALETTE.violet },
      { label: "MIN", val: "58k", x: 1.8, h: 1.1, color: PALETTE.amber },
      { label: "MAX", val: "145k", x: 3.6, h: 2.4, color: PALETTE.emerald },
    ];
    const pillars = kpis.map((k) => {
      const m = makeBox(1.05, k.h, 1.05, k.color, { emissiveIntensity: 0.35 });
      m.position.set(k.x, k.h / 2, 0);
      m.scale.y = 0.05;
      root.add(m);
      const lbl = makeLabel(`${k.label}: ${k.val}`, { fontSize: 22, border: "#22d3ee", scale: 0.62 });
      lbl.position.set(k.x, k.h + 0.65, 0);
      root.add(lbl);
      return { mesh: m, lbl, h: k.h };
    });

    const drops = [];
    for (let i = 0; i < 12; i++) {
      const d = makeBox(0.38, 0.28, 0.38, PALETTE.cyan, { emissiveIntensity: 0.55 });
      root.add(d);
      drops.push({ mesh: d, offset: i / 12, ang: (i / 12) * Math.PI * 2 });
    }

    return {
      camPos: [0, 5.2, 12.2],
      target: [0, 1.8, 0],
      update(t, _dt, step) {
        funnel.visible = step <= 2;
        funnel.rotation.y = t * 0.4;
        drops.forEach((d) => {
          const u = (t * 0.45 + d.offset) % 1;
          d.mesh.visible = step <= 2;
          d.mesh.position.set(
            Math.cos(d.ang + t) * lerp(2.1, 0.2, u),
            lerp(4.4, 1.2, u),
            Math.sin(d.ang + t) * lerp(2.1, 0.2, u)
          );
        });
        pillars.forEach((p) => {
          const targetS = step >= 2 ? 1 : 0.08;
          p.mesh.scale.y = lerp(p.mesh.scale.y, targetS, 0.08);
          p.mesh.position.y = (p.h * p.mesh.scale.y) / 2;
          p.lbl.visible = step >= 2;
        });
      },
    };
  });

  // Topic 9: GROUP BY (rows cluster into department islands)
  registerScene("group_by", (root) => {
    const groups = [
      { label: "Dept 1: Eng", x: -4.2, color: PALETTE.cyan, count: 4 },
      { label: "Dept 2: Data", x: -1.4, color: PALETTE.indigo, count: 4 },
      { label: "Dept 3: Prod", x: 1.4, color: PALETTE.emerald, count: 2 },
      { label: "Dept 4: Mktg", x: 4.2, color: PALETTE.amber, count: 2 },
    ];
    const blocks = [];
    groups.forEach((g, gi) => {
      const pad = makeCylinder(1.15, 1.25, 0.22, g.color, { emissiveIntensity: 0.22, transparent: true, opacity: 0.65 });
      pad.position.set(g.x, 0.11, 0);
      root.add(pad);
      const lbl = makeLabel(g.label, { fontSize: 24, border: "#22d3ee", scale: 0.68 });
      lbl.position.set(g.x, 3.2, 0);
      root.add(lbl);
      for (let i = 0; i < g.count; i++) {
        const b = makeBox(0.9, 0.42, 0.9, g.color, { emissiveIntensity: 0.35 });
        const mixX = ((gi * 4 + i) % 6 - 2.5) * 1.65;
        const mixZ = (Math.floor((gi * 4 + i) / 6) - 0.5) * 2.2;
        b.position.set(mixX, 0.5, mixZ);
        root.add(b);
        blocks.push({ mesh: b, mixX, mixZ, gx: g.x, stackY: 0.52 + i * 0.52 });
      }
    });

    return {
      camPos: [0, 5.8, 12.2],
      target: [0, 1.4, 0],
      update(t, _dt, step) {
        blocks.forEach((b, idx) => {
          const tx = step >= 1 ? b.gx : b.mixX;
          const ty = step >= 1 ? b.stackY + (step >= 2 ? 0.18 + Math.sin(t * 2 + idx) * 0.05 : 0) : 0.6;
          const tz = step >= 1 ? 0 : b.mixZ;
          lerpVec(b.mesh.position, tx, ty, tz, 0.07);
        });
      },
    };
  });

  // Topic 10: HAVING Clause (2-stage WHERE -> GROUP BY -> HAVING gate)
  registerScene("having_clause", (root) => {
    const groups = [
      { label: "Dept 1 (4)", x: -4.2, count: 4, pass: true, color: PALETTE.cyan },
      { label: "Dept 2 (4)", x: -1.4, count: 4, pass: true, color: PALETTE.indigo },
      { label: "Dept 3 (2)", x: 1.4, count: 2, pass: false, color: PALETTE.amber },
      { label: "Dept 5 (2)", x: 4.2, count: 2, pass: false, color: PALETTE.rose },
    ];
    const stacks = groups.map((g) => {
      const sg = new THREE.Group();
      for (let i = 0; i < g.count; i++) {
        const b = makeBox(1.1, 0.45, 1.1, g.color, { emissiveIntensity: 0.3 });
        b.position.y = 0.28 + i * 0.5;
        sg.add(b);
      }
      const lbl = makeLabel(g.label, { fontSize: 24, border: g.pass ? "#10b981" : "#f43f5e", scale: 0.68 });
      lbl.position.y = g.count * 0.52 + 0.6;
      sg.add(lbl);
      sg.position.set(g.x, 0, -1.6);
      root.add(sg);
      return { sg, pass: g.pass, x: g.x };
    });

    const gate = new THREE.Mesh(
      new THREE.BoxGeometry(11.4, 3.2, 0.12),
      new THREE.MeshBasicMaterial({ color: PALETTE.amber, transparent: true, opacity: 0.2 })
    );
    gate.position.set(0, 1.6, 0.4);
    root.add(gate);
    const gateLbl = makeLabel("HAVING COUNT(*) >= 3", { border: "#f59e0b", scale: 0.9 });
    gateLbl.position.set(0, 3.55, 0.4);
    root.add(gateLbl);

    return {
      camPos: [0.5, 5.5, 12.2],
      target: [0, 1.4, 0],
      update(t, _dt, step) {
        gate.visible = step >= 2;
        gateLbl.visible = step >= 2;
        stacks.forEach((st, i) => {
          const tz = step >= 3 ? (st.pass ? 2.5 : -2.6) : step === 2 ? -0.6 + Math.sin(t * 2 + i) * 0.08 : -1.8;
          st.sg.position.z = lerp(st.sg.position.z, tz, 0.07);
          st.sg.children.forEach((c) => {
            if (c.isMesh) {
              c.material.transparent = true;
              c.material.opacity = lerp(c.material.opacity, step >= 3 && !st.pass ? 0.25 : 1, 0.08);
            }
          });
        });
      },
    };
  });
})();
