/* SQL VISION — Bespoke Interactive 3D Scenes for Topics 11–20 */
(function () {
  const { PALETTE, makeLabel, makeBox, makeCylinder, makeSphere, makeCurveTube, lerp, lerpVec, registerScene } = window.SQLVision3D;

  // Topic 11: SQL Constraints (protective glowing shields)
  registerScene("constraints", (root) => {
    const shields = [
      { label: "NOT NULL", color: PALETTE.cyan, x: -3.2 },
      { label: "UNIQUE", color: PALETTE.indigo, x: -0.2 },
      { label: "CHECK > 0", color: PALETTE.emerald, x: 2.8 },
    ];
    shields.forEach((s) => {
      const sh = new THREE.Mesh(
        new THREE.CylinderGeometry(1.15, 1.15, 0.14, 6),
        new THREE.MeshStandardMaterial({ color: s.color, emissive: s.color, emissiveIntensity: 0.35, transparent: true, opacity: 0.45 })
      );
      sh.rotation.z = Math.PI / 2;
      sh.position.set(s.x, 1.5, 0);
      root.add(sh);
      const lbl = makeLabel(s.label, { fontSize: 24, border: "#22d3ee", scale: 0.7 });
      lbl.position.set(s.x, 3.05, 0);
      root.add(lbl);
    });

    const validRow = makeBox(1.1, 0.6, 0.9, PALETTE.emerald, { emissiveIntensity: 0.6 });
    const badRow = makeBox(1.1, 0.6, 0.9, PALETTE.rose, { emissiveIntensity: 0.6 });
    root.add(validRow, badRow);

    const vLbl = makeLabel("VALID ROW", { fontSize: 20, border: "#10b981", scale: 0.54 });
    vLbl.position.set(0, 0.72, 0);
    validRow.add(vLbl);

    const bLbl = makeLabel("BAD: NULL/DUP", { fontSize: 20, border: "#f43f5e", scale: 0.54 });
    bLbl.position.set(0, 0.72, 0);
    badRow.add(bLbl);

    return {
      camPos: [0.5, 4.8, 12.2],
      target: [0, 1.4, 0],
      update(t, _dt, step) {
        const vx = lerp(-5.5, 5.2, Math.min(1, (t * 0.26) % 1));
        validRow.position.set(step >= 3 ? 5.0 : vx, 1.5, -1.0);
        const bx = step === 0 ? -4.2 : step === 1 ? -1.1 : -3.8;
        const by = step === 2 ? 0.35 : 1.5;
        lerpVec(badRow.position, bx, by, 1.0, 0.08);
      },
    };
  });

  // Topic 12: Primary Key and Foreign Key (glowing relational bridges)
  registerScene("keys_fk", (root) => {
    const parentX = -3.8, childX = 3.8;
    const depts = [
      { id: "PK: 1 Eng", z: -2.2, color: PALETTE.amber },
      { id: "PK: 2 Data", z: 0, color: PALETTE.cyan },
      { id: "PK: 3 Prod", z: 2.2, color: PALETTE.emerald },
    ];
    const emps = [
      { id: "Aarav (FK:1)", z: -2.6, pIdx: 0 },
      { id: "Priya (FK:1)", z: -1.3, pIdx: 0 },
      { id: "Ananya (FK:2)", z: 0, pIdx: 1 },
      { id: "Sneha (FK:2)", z: 1.3, pIdx: 1 },
      { id: "Kabir (FK:3)", z: 2.6, pIdx: 2 },
    ];

    const pLbl = makeLabel("DEPARTMENTS (PK)", { border: "#f59e0b", scale: 0.78 });
    pLbl.position.set(parentX, 2.8, 0);
    root.add(pLbl);
    const cLbl = makeLabel("EMPLOYEES (FK)", { border: "#22d3ee", scale: 0.78 });
    cLbl.position.set(childX, 2.8, 0);
    root.add(cLbl);

    depts.forEach((d) => {
      const sp = makeSphere(0.56, d.color, { emissiveIntensity: 0.5 });
      sp.position.set(parentX, 1.0, d.z);
      root.add(sp);
      const l = makeLabel(d.id, { fontSize: 20, border: "#f59e0b", scale: 0.54 });
      l.position.set(parentX - 1.3, 1.0, d.z);
      root.add(l);
    });

    const bridges = [];
    emps.forEach((e) => {
      const p = depts[e.pIdx];
      const box = makeBox(1.2, 0.5, 0.72, PALETTE.slate, { emissive: p.color, emissiveIntensity: 0.25 });
      box.position.set(childX, 1.0, e.z);
      root.add(box);
      const l = makeLabel(e.id, { fontSize: 20, border: "#22d3ee", scale: 0.52 });
      l.position.set(childX + 1.55, 1.0, e.z);
      root.add(l);
      const tube = makeCurveTube(
        new THREE.Vector3(parentX + 0.55, 1.0, p.z),
        new THREE.Vector3(childX - 0.6, 1.0, e.z),
        1.1,
        p.color,
        0.045
      );
      root.add(tube.mesh);
      bridges.push(tube);
    });

    return {
      camPos: [0, 6.2, 12.2],
      target: [0, 1.0, 0],
      update(t, _dt, step) {
        bridges.forEach((b, i) => {
          b.mesh.visible = step >= 1;
          b.mesh.material.opacity = 0.5 + Math.sin(t * 3 + i) * 0.25;
        });
      },
    };
  });

  // Topic 13: SQL Joins (interactive 3D Venn cylinders with mode buttons!)
  registerScene("sql_joins", (root) => {
    const leftCyl = makeCylinder(2.2, 2.2, 0.55, PALETTE.cyan, { transparent: true, opacity: 0.35, emissiveIntensity: 0.3 });
    leftCyl.position.set(-1.35, 0.6, 0);
    root.add(leftCyl);

    const rightCyl = makeCylinder(2.2, 2.2, 0.55, PALETTE.indigo, { transparent: true, opacity: 0.35, emissiveIntensity: 0.3 });
    rightCyl.position.set(1.35, 0.6, 0);
    root.add(rightCyl);

    const interMesh = makeCylinder(1.05, 1.05, 0.85, PALETTE.emerald, { transparent: true, opacity: 0.82, emissiveIntensity: 0.65 });
    interMesh.scale.set(0.9, 1, 1.45);
    interMesh.position.set(0, 0.72, 0);
    root.add(interMesh);

    const lLbl = makeLabel("LEFT TABLE (A)", { border: "#22d3ee", scale: 0.75 });
    lLbl.position.set(-2.6, 2.1, 0);
    root.add(lLbl);
    const rLbl = makeLabel("RIGHT TABLE (B)", { border: "#818cf8", scale: 0.75 });
    rLbl.position.set(2.6, 2.1, 0);
    root.add(rLbl);
    const modeLbl = makeLabel("INNER JOIN", { border: "#10b981", scale: 0.92 });
    modeLbl.position.set(0, 3.0, 0);
    root.add(modeLbl);

    function applyJoin(joinType) {
      if (joinType === "INNER") {
        leftCyl.material.opacity = 0.16;
        rightCyl.material.opacity = 0.16;
        interMesh.material.opacity = 0.9;
        interMesh.material.color.setHex(PALETTE.emerald);
      } else if (joinType === "LEFT") {
        leftCyl.material.opacity = 0.85;
        rightCyl.material.opacity = 0.14;
        interMesh.material.opacity = 0.9;
      } else if (joinType === "RIGHT") {
        leftCyl.material.opacity = 0.14;
        rightCyl.material.opacity = 0.85;
        interMesh.material.opacity = 0.9;
      } else {
        leftCyl.material.opacity = 0.78;
        rightCyl.material.opacity = 0.78;
        interMesh.material.opacity = 0.9;
      }
    }

    return {
      camPos: [0, 6.2, 8.8],
      target: [0, 0.9, 0],
      modes: [
        { id: "INNER", label: "INNER JOIN" },
        { id: "LEFT", label: "LEFT JOIN" },
        { id: "RIGHT", label: "RIGHT JOIN" },
        { id: "FULL", label: "FULL OUTER" },
      ],
      onStep(s) {
        if (s === 0) applyJoin("INNER");
        else if (s === 1) applyJoin("LEFT");
        else if (s === 2) applyJoin("FULL");
        else applyJoin("INNER");
      },
      onMode(m) {
        applyJoin(m);
      },
      update(t, _dt, _s, mode) {
        const active = mode || "INNER";
        applyJoin(active);
        interMesh.position.y = 0.75 + Math.sin(t * 2.5) * 0.08;
        leftCyl.position.y = 0.6 + (active === "LEFT" || active === "FULL" ? Math.sin(t * 2) * 0.07 : 0);
        rightCyl.position.y = 0.6 + (active === "RIGHT" || active === "FULL" ? Math.sin(t * 2) * 0.07 : 0);
      },
    };
  });

  // Topic 14: Subqueries (nested glowing chamber feeding upward)
  registerScene("subqueries", (root) => {
    const outer = makeBox(6.2, 3.8, 4.2, PALETTE.indigo, {
      transparent: true,
      opacity: 0.12,
      edges: true,
      edgeColor: PALETTE.cyan,
      edgeOpacity: 0.55,
    });
    outer.position.set(0, 1.9, 0);
    root.add(outer);

    const inner = makeBox(2.6, 1.5, 2.0, PALETTE.amber, {
      transparent: true,
      opacity: 0.45,
      emissiveIntensity: 0.55,
      edgeColor: PALETTE.amber,
    });
    inner.position.set(0, 1.15, 0);
    root.add(inner);

    const outerLbl = makeLabel("OUTER: WHERE salary > ( ... )", { border: "#22d3ee", scale: 0.85 });
    outerLbl.position.set(0, 4.3, 0);
    root.add(outerLbl);
    const innerLbl = makeLabel("INNER: AVG(salary) = 96.2k", { fontSize: 22, border: "#f59e0b", scale: 0.66 });
    innerLbl.position.set(0, 2.25, 0);
    root.add(innerLbl);

    const pulse = makeSphere(0.32, PALETTE.amber, { emissiveIntensity: 0.9 });
    root.add(pulse);

    return {
      camPos: [5.5, 4.8, 9.6],
      target: [0, 1.8, 0],
      update(t, _dt, step) {
        inner.rotation.y = t * 0.35;
        inner.material.emissiveIntensity = step === 0 ? 0.75 + Math.sin(t * 5) * 0.2 : 0.32;
        const u = (t * 0.48) % 1;
        pulse.visible = step >= 1;
        pulse.position.set(0, lerp(1.15, 3.6, u), 0);
        outer.material.opacity = step >= 2 ? 0.2 + Math.sin(t * 3) * 0.05 : 0.08;
      },
    };
  });

  // Topic 15: SQL Views (base table projected through a holographic glass lens)
  registerScene("sql_views", (root) => {
    for (let r = 0; r < 5; r++) {
      const col = r < 3 ? PALETTE.emerald : PALETTE.slate;
      const b = makeBox(3.6, 0.38, 1.3, col, { emissiveIntensity: r < 3 ? 0.25 : 0.05 });
      b.position.set(0, 0.25 + r * 0.48, 0);
      root.add(b);
    }
    const baseLbl = makeLabel("BASE TABLE: employees", { fontSize: 22, border: "#64748b", scale: 0.68 });
    baseLbl.position.set(0, 0.4, 1.5);
    root.add(baseLbl);

    const lens = new THREE.Mesh(
      new THREE.PlaneGeometry(5.2, 2.2),
      new THREE.MeshBasicMaterial({ color: PALETTE.cyan, transparent: true, opacity: 0.24, side: THREE.DoubleSide })
    );
    lens.rotation.x = -Math.PI / 2;
    lens.position.set(0, 3.0, 0);
    root.add(lens);
    const lensLbl = makeLabel("VIEW: high_earners (virtual)", { border: "#22d3ee", scale: 0.85 });
    lensLbl.position.set(0, 4.9, 0);
    root.add(lensLbl);

    const virtualRows = [];
    for (let r = 0; r < 3; r++) {
      const vb = makeBox(3.1, 0.32, 1.1, PALETTE.cyan, { transparent: true, opacity: 0.68, emissiveIntensity: 0.55 });
      vb.position.set(0, 3.55 + r * 0.42, 0);
      root.add(vb);
      virtualRows.push(vb);
    }

    return {
      camPos: [5.5, 5.2, 9.8],
      target: [0, 2.3, 0],
      update(t, _dt, step) {
        lens.material.opacity = step >= 1 ? 0.28 + Math.sin(t * 2.5) * 0.06 : 0.1;
        virtualRows.forEach((vb, i) => {
          vb.visible = step >= 1;
          vb.position.y = lerp(vb.position.y, (step >= 2 ? 3.55 : 2.95) + i * 0.42 + Math.sin(t * 2 + i) * 0.05, 0.08);
        });
      },
    };
  });

  // Topic 16: SQL Indexes (glowing 3D B-Tree traversal)
  registerScene("sql_indexes", (root) => {
    const nodes = [
      { id: "ROOT [50]", x: 0, y: 4.0, parent: null, path: true },
      { id: "10–49", x: -3.2, y: 2.4, parent: 0, path: false },
      { id: "50–100", x: 3.2, y: 2.4, parent: 0, path: true },
      { id: "12", x: -4.6, y: 0.8, parent: 1, path: false },
      { id: "34", x: -1.8, y: 0.8, parent: 1, path: false },
      { id: "64", x: 1.8, y: 0.8, parent: 2, path: false },
      { id: "88 ★", x: 4.6, y: 0.8, parent: 2, path: true },
    ];
    const meshes = nodes.map((n) => {
      const m = makeBox(1.4, 0.65, 0.85, n.path ? PALETTE.cyan : PALETTE.slate, { emissiveIntensity: n.path ? 0.45 : 0.1 });
      m.position.set(n.x, n.y, 0);
      root.add(m);
      const l = makeLabel(n.id, { fontSize: 22, border: n.path ? "#22d3ee" : "#64748b", scale: 0.6 });
      l.position.set(n.x, n.y + 0.65, 0);
      root.add(l);
      if (n.parent !== null) {
        const p = nodes[n.parent];
        const edge = makeCurveTube(new THREE.Vector3(p.x, p.y - 0.3, 0), new THREE.Vector3(n.x, n.y + 0.3, 0), 0.15, n.path ? PALETTE.emerald : PALETTE.slateLight, n.path ? 0.06 : 0.03);
        root.add(edge.mesh);
      }
      return { mesh: m, path: n.path };
    });

    const pulse = makeSphere(0.28, PALETTE.emerald, { emissiveIntensity: 0.9 });
    root.add(pulse);

    return {
      camPos: [0, 4.2, 11.4],
      target: [0, 2.2, 0],
      update(t, _dt, step) {
        const activeIdx = step === 0 ? 0 : step === 1 ? 2 : 6;
        meshes.forEach((m, i) => {
          m.mesh.material.emissiveIntensity = i === activeIdx ? 0.85 + Math.sin(t * 5) * 0.15 : m.path ? 0.35 : 0.08;
        });
        const target = nodes[activeIdx];
        lerpVec(pulse.position, target.x, target.y, 0.62, 0.08);
      },
    };
  });

  // Topic 17: SQL Functions (input cube transformed by glowing pods)
  registerScene("sql_functions", (root) => {
    const pods = [
      { label: "UPPER()", x: -2.8, color: PALETTE.cyan },
      { label: "COALESCE()", x: 0, color: PALETTE.indigo },
      { label: "CASE WHEN", x: 2.8, color: PALETTE.emerald },
    ];
    pods.forEach((p) => {
      const pod = makeCylinder(0.9, 0.9, 2.0, p.color, { transparent: true, opacity: 0.32, emissiveIntensity: 0.45 });
      pod.position.set(p.x, 1.3, 0);
      root.add(pod);
      const l = makeLabel(p.label, { fontSize: 24, border: "#22d3ee", scale: 0.68 });
      l.position.set(p.x, 2.8, 0);
      root.add(l);
    });
    const tokens = [];
    for (let i = 0; i < 4; i++) {
      const tok = makeBox(0.55, 0.55, 0.55, PALETTE.amber, { emissiveIntensity: 0.5 });
      root.add(tok);
      tokens.push({ mesh: tok, off: i * 0.25 });
    }
    return {
      camPos: [0, 4.4, 11.4],
      target: [0, 1.4, 0],
      update(t) {
        tokens.forEach((tk) => {
          const u = (t * 0.26 + tk.off) % 1;
          const x = lerp(-5.0, 5.0, u);
          tk.mesh.position.set(x, 1.3 + Math.sin(u * Math.PI * 6) * 0.14, 0);
          tk.mesh.rotation.y = t * 1.6;
          tk.mesh.rotation.x = t * 1.1;
          const col = x < -2.8 ? PALETTE.amber : x < 0 ? PALETTE.cyan : x < 2.8 ? PALETTE.indigo : PALETTE.emerald;
          tk.mesh.material.color.setHex(col);
          tk.mesh.material.emissive.setHex(col);
        });
      },
    };
  });

  // Topic 18: Advanced SQL Queries (multi-stage CTE pipeline)
  registerScene("advanced_queries", (root) => {
    const stages = [
      { label: "CTE 1: dept_avg", x: -4.2, color: PALETTE.cyan },
      { label: "CTE 2: top_teams", x: -1.4, color: PALETTE.indigo },
      { label: "UNION ALL", x: 1.4, color: PALETTE.violet },
      { label: "FINAL SELECT", x: 4.2, color: PALETTE.emerald },
    ];
    const blocks = stages.map((s, i) => {
      const b = makeBox(1.8, 1.4 + (i % 2) * 0.4, 1.6, s.color, { emissiveIntensity: 0.28 });
      b.position.set(s.x, 1.2, 0);
      root.add(b);
      const l = makeLabel(s.label, { fontSize: 22, border: "#22d3ee", scale: 0.66 });
      l.position.set(s.x, 2.9, 0);
      root.add(l);
      if (i < stages.length - 1) {
        const pipe = makeCurveTube(new THREE.Vector3(s.x + 0.9, 1.2, 0), new THREE.Vector3(stages[i + 1].x - 0.9, 1.2, 0), 0.35, PALETTE.cyan, 0.055);
        root.add(pipe.mesh);
      }
      return b;
    });
    return {
      camPos: [0, 5.0, 12.2],
      target: [0, 1.4, 0],
      update(t, _dt, step) {
        blocks.forEach((b, i) => {
          b.material.emissiveIntensity = i === step ? 0.72 + Math.sin(t * 4) * 0.15 : 0.18;
          b.position.y = lerp(b.position.y, i === step ? 1.55 : 1.15, 0.08);
        });
      },
    };
  });

  // Topic 19: Window Functions (sliding glass window frame over partitions)
  registerScene("window_functions", (root) => {
    const partitions = [
      { label: "Eng", x: -2.8, vals: [3, 2, 1], color: PALETTE.cyan },
      { label: "Data", x: 0.2, vals: [3, 2, 1], color: PALETTE.indigo },
      { label: "Prod", x: 3.2, vals: [2, 1], color: PALETTE.emerald },
    ];
    partitions.forEach((p) => {
      const l = makeLabel(`PARTITION: ${p.label}`, { fontSize: 22, border: "#22d3ee", scale: 0.64 });
      l.position.set(p.x, 3.8, 0);
      root.add(l);
      p.vals.forEach((v, i) => {
        const w = 1.65;
        const bar = makeBox(w, 0.5, 0.9, p.color, { emissiveIntensity: 0.28 });
        bar.position.set(p.x, 0.5 + i * 0.92, 0);
        root.add(bar);
        const rl = makeLabel(`#${v}`, { fontSize: 20, border: "#f59e0b", scale: 0.45 });
        rl.position.set(p.x + 1.18, 0.5 + i * 0.92, 0);
        root.add(rl);
      });
    });

    const winFrame = makeBox(9.2, 1.05, 1.45, PALETTE.amber, {
      transparent: true,
      opacity: 0.16,
      edges: true,
      edgeColor: PALETTE.amber,
      edgeOpacity: 0.9,
    });
    winFrame.position.set(0.2, 1.4, 0);
    root.add(winFrame);
    const wLbl = makeLabel("OVER (PARTITION BY dept_id ORDER BY salary DESC)", { fontSize: 22, border: "#f59e0b", scale: 0.78 });
    wLbl.position.set(0.2, 4.45, 0);
    root.add(wLbl);

    return {
      camPos: [0.4, 5.2, 12.2],
      target: [0.2, 1.8, 0],
      update(t) {
        winFrame.position.y = 1.4 + Math.sin(t * 1.4) * 0.92;
      },
    };
  });

  // Topic 20: Real-World SQL Projects (3D executive analytics city)
  registerScene("real_world_projects", (root) => {
    const towers = [
      { label: "DEPARTMENTS", x: -4.2, z: -1.8, h: 2.2, color: PALETTE.cyan },
      { label: "EMPLOYEES", x: -1.4, z: 0.8, h: 3.4, color: PALETTE.indigo },
      { label: "PROJECTS", x: 1.4, z: -1.4, h: 2.6, color: PALETTE.violet },
      { label: "CUSTOMERS", x: 4.0, z: 0.6, h: 2.8, color: PALETTE.amber },
      { label: "ORDERS KPI", x: 0.2, z: 2.6, h: 4.1, color: PALETTE.emerald },
    ];
    towers.forEach((tw) => {
      const m = makeBox(1.5, tw.h, 1.5, tw.color, { emissiveIntensity: 0.35 });
      m.position.set(tw.x, tw.h / 2, tw.z);
      root.add(m);
      const l = makeLabel(tw.label, { fontSize: 20, border: "#22d3ee", scale: 0.56 });
      l.position.set(tw.x, tw.h + 0.55, tw.z);
      root.add(l);
    });
    for (let i = 0; i < towers.length - 1; i++) {
      const a = towers[i], b = towers[i + 1];
      const arc = makeCurveTube(new THREE.Vector3(a.x, a.h, a.z), new THREE.Vector3(b.x, b.h, b.z), 1.0, PALETTE.cyan, 0.045);
      root.add(arc.mesh);
    }
    const crown = makeSphere(0.42, PALETTE.emerald, { emissiveIntensity: 0.9 });
    crown.position.set(0.2, 4.9, 2.6);
    root.add(crown);

    return {
      camPos: [6.8, 6.2, 10.6],
      target: [0, 1.8, 0.3],
      update(t) {
        root.rotation.y = Math.sin(t * 0.16) * 0.25;
        crown.position.y = 4.9 + Math.sin(t * 3) * 0.18;
      },
    };
  });
})();
