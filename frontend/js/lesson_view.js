/* SQL VISION — Lesson View: Interactive 3D Canvas + Steps + Examples + Sandbox + 5-Q Quiz */
(function () {
  const { State, destroyCharts, destroyScene, escapeHtml, levelBadgeClass, toast, renderResultTable } = window.AppState;

  async function renderLesson(container, topicId) {
    destroyCharts();
    destroyScene();
    State.activeTopicId = topicId;
    container.innerHTML = `<div class="loading-state"><div class="spinner"></div><span>Loading 3D SQL Lab for Topic ${topicId}...</span></div>`;

    let topic;
    try {
      topic = await window.API.getTopic(topicId);
    } catch (err) {
      toast(err.message, "error");
      window.App.navigate("courses");
      return;
    }

    let currentStep = 0;
    let isPlaying = true;
    const quizAnswers = {};
    const letters = ["A", "B", "C", "D"];

    container.innerHTML = `
      <div class="page-header">
        <div>
          <div style="display:flex;gap:8px;align-items:center;margin-bottom:8px;">
            <button class="btn btn-secondary btn-sm" id="back-courses-btn">← All Topics</button>
            <span class="badge ${levelBadgeClass(topic.level)}">${escapeHtml(topic.level)}</span>
            <span class="badge badge-locked">TOPIC ${topic.id} OF 20</span>
            ${topic.progress.completed ? `<span class="badge badge-beginner">✓ Completed${topic.progress.tested_out ? " (Tested Out)" : ""}</span>` : ""}
          </div>
          <h1>${escapeHtml(topic.title)}</h1>
          <p>${escapeHtml(topic.tagline)}</p>
        </div>
        <div style="display:flex;gap:8px;">
          ${topic.prev_topic ? `<button class="btn btn-secondary btn-sm" id="prev-topic-btn">← #${topic.prev_topic.id}</button>` : ""}
          ${topic.next_topic && topic.next_topic.unlocked ? `<button class="btn btn-primary btn-sm" id="next-topic-btn">Next #${topic.next_topic.id} →</button>` : ""}
        </div>
      </div>

      <!-- 3D Visualization + Step-by-Step Guide -->
      <div class="lesson-grid">
        <div class="card viewer-card">
          <div class="viewer-topbar">
            <span style="font-size:13px;font-weight:700;color:var(--cyan);">🧊 Interactive 3D Visualization</span>
            <div class="mode-pills" id="scene-modes"></div>
          </div>
          <div class="viewer-canvas" id="lesson-3d-canvas"></div>
          <div class="viewer-controls">
            <span style="font-size:12px;color:var(--text-muted);">Drag to orbit · Scroll to zoom</span>
            <div style="display:flex;gap:8px;">
              <button class="btn btn-secondary btn-sm" id="btn-prev-step">Prev Step</button>
              <button class="btn btn-secondary btn-sm" id="btn-next-step">Next Step</button>
              <button class="btn btn-secondary btn-sm" id="btn-play-toggle">⏸ Pause</button>
              <button class="btn btn-secondary btn-sm" id="btn-reset-cam">↺ Reset View</button>
            </div>
          </div>
        </div>

        <div class="card" style="display:flex;flex-direction:column;">
          <div class="card-title"><span>Step-by-Step Explanation</span><span style="font-size:12px;color:var(--text-dim);">Click steps to animate 3D</span></div>
          <div class="step-list" id="step-list">
            ${topic.steps.map((s, idx) => `
              <div class="step-item ${idx === 0 ? "active" : ""}" data-step="${idx}">
                <h4>${escapeHtml(s.title)}</h4>
                <p>${escapeHtml(s.description)}</p>
              </div>
            `).join("")}
          </div>
        </div>
      </div>

      <!-- Theory Summary + Key Concepts -->
      <div class="grid-2" style="margin-bottom:22px;">
        <div class="card">
          <div class="card-title"><span>Beginner-Friendly Overview</span></div>
          <p style="color:#cbd5e1;font-size:14.5px;line-height:1.7;">${escapeHtml(topic.summary)}</p>
        </div>
        <div class="card">
          <div class="card-title"><span>Key Concepts to Remember</span></div>
          <ul style="padding-left:18px;display:flex;flex-direction:column;gap:8px;color:#cbd5e1;font-size:14px;">
            ${topic.key_concepts.map((kc) => `<li>${escapeHtml(kc)}</li>`).join("")}
          </ul>
        </div>
      </div>

      <!-- Practical SQL Examples -->
      <div class="card" style="margin-bottom:22px;">
        <div class="card-title"><span>Practical SQL Examples (Click "Load & Run" to execute live!)</span></div>
        <div class="grid-2">
          ${topic.examples.map((ex, i) => `
            <div style="background:rgba(5,10,20,0.52);border:1px solid var(--border);border-radius:12px;padding:14px;">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;">
                <strong style="font-size:14px;">${escapeHtml(ex.title)}</strong>
                <button class="btn btn-primary btn-sm run-example-btn" data-idx="${i}">▶ Load & Run</button>
              </div>
              <p style="font-size:12.5px;color:var(--text-dim);margin-bottom:10px;">${escapeHtml(ex.description)}</p>
              <pre class="code-block">${escapeHtml(ex.sql)}</pre>
            </div>
          `).join("")}
        </div>
      </div>

      <!-- Interactive Learning Activity & Query Execution Demo -->
      <div class="card" style="margin-bottom:22px;border-color:rgba(34,211,238,0.35);">
        <div class="card-title">
          <span>🧪 Interactive Activity: ${escapeHtml(topic.activity.title)}</span>
          <div style="display:flex;gap:8px;">
            <button class="btn btn-secondary btn-sm" id="show-hint-btn">Hint</button>
            <button class="btn btn-secondary btn-sm" id="load-solution-btn">Load Solution</button>
          </div>
        </div>
        <p style="color:#cbd5e1;font-size:14px;margin-bottom:10px;">${escapeHtml(topic.activity.prompt)}</p>
        <div id="activity-hint" style="display:none;margin-bottom:10px;" class="explain-box">${escapeHtml(topic.activity.hint)}</div>
        <textarea class="sql-editor" id="lesson-sql-input" spellcheck="false">${escapeHtml(topic.examples[0].sql)}</textarea>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px;flex-wrap:wrap;gap:10px;">
          <span style="font-size:12px;color:var(--text-muted);">Tables: <code>departments</code>, <code>employees</code>, <code>projects</code>, <code>employee_projects</code>, <code>customers</code>, <code>orders</code>, view <code>high_earners</code></span>
          <button class="btn btn-emerald btn-sm" id="lesson-run-btn">▶ Run SQL Query</button>
        </div>
        <div id="lesson-sql-result"></div>
      </div>

      <!-- Topic-Wise 5-Question Assessment -->
      <div class="card" id="topic-quiz-card">
        <div class="card-title">
          <span>📝 Topic ${topic.id} Assessment (5 Questions · 1 Mark Each)</span>
          <span class="badge badge-amber">Score ≥ 3/5 to unlock next topic</span>
        </div>
        <div id="topic-quiz-area"></div>
      </div>
    `;

    // Initialize 3D Scene
    const host = document.getElementById("lesson-3d-canvas");
    if (host && window.SQLVision3D) {
      const mgr = new window.SQLVision3D.SceneManager(host);
      const modes = mgr.load(topic.scene_type);
      State.activeSceneMgr = mgr;

      const modeBox = document.getElementById("scene-modes");
      if (modes && modes.length) {
        modeBox.innerHTML = modes.map((m, idx) => `
          <button class="filter-pill ${idx === 0 ? "active" : ""}" style="padding:4px 10px;font-size:11.5px;" data-mode="${escapeHtml(m.id)}">${escapeHtml(m.label)}</button>
        `).join("");
        modeBox.querySelectorAll("button").forEach((b) => {
          b.onclick = () => {
            modeBox.querySelectorAll("button").forEach((x) => x.classList.remove("active"));
            b.classList.add("active");
            mgr.setMode(b.dataset.mode);
          };
        });
      }

      const setActiveStep = (idx) => {
        currentStep = (idx + topic.steps.length) % topic.steps.length;
        mgr.setStep(currentStep);
        container.querySelectorAll(".step-item").forEach((el) => {
          el.classList.toggle("active", Number(el.dataset.step) === currentStep);
        });
      };

      container.querySelectorAll(".step-item").forEach((el) => {
        el.onclick = () => setActiveStep(Number(el.dataset.step));
      });
      document.getElementById("btn-prev-step").onclick = () => setActiveStep(currentStep - 1);
      document.getElementById("btn-next-step").onclick = () => setActiveStep(currentStep + 1);
      document.getElementById("btn-reset-cam").onclick = () => mgr.resetCamera();
      const playBtn = document.getElementById("btn-play-toggle");
      playBtn.onclick = () => {
        isPlaying = !isPlaying;
        mgr.setPlaying(isPlaying);
        playBtn.textContent = isPlaying ? "⏸ Pause" : "▶ Play";
      };
    }

    // Navigation buttons
    document.getElementById("back-courses-btn").onclick = () => window.App.navigate("courses");
    const prevBtn = document.getElementById("prev-topic-btn");
    if (prevBtn) prevBtn.onclick = () => window.App.openLesson(topic.prev_topic.id);
    const nextBtn = document.getElementById("next-topic-btn");
    if (nextBtn) nextBtn.onclick = () => window.App.openLesson(topic.next_topic.id);

    // SQL runner
    const sqlInput = document.getElementById("lesson-sql-input");
    const resultBox = document.getElementById("lesson-sql-result");

    async function runLessonSql() {
      const sql = sqlInput.value.trim();
      if (!sql) return;
      resultBox.innerHTML = `<p style="color:var(--text-dim);margin-top:10px;">Executing query...</p>`;
      try {
        const res = await window.API.runQuery(sql, topic.id);
        resultBox.innerHTML = renderResultTable(res);
        if (res.ok) toast(`Query succeeded (${res.row_count} rows, ${res.execution_ms} ms)`, "success");
      } catch (err) {
        resultBox.innerHTML = `<div class="form-error" style="margin-top:10px;">${escapeHtml(err.message)}</div>`;
      }
    }

    document.getElementById("lesson-run-btn").onclick = runLessonSql;
    container.querySelectorAll(".run-example-btn").forEach((btn) => {
      btn.onclick = () => {
        const ex = topic.examples[Number(btn.dataset.idx)];
        sqlInput.value = ex.sql;
        runLessonSql();
        sqlInput.scrollIntoView({ behavior: "smooth", block: "center" });
      };
    });
    document.getElementById("show-hint-btn").onclick = () => {
      const h = document.getElementById("activity-hint");
      h.style.display = h.style.display === "none" ? "block" : "none";
    };
    document.getElementById("load-solution-btn").onclick = () => {
      sqlInput.value = topic.activity.solution_sql;
      runLessonSql();
    };

    // 5-Question Topic Assessment
    const quizArea = document.getElementById("topic-quiz-area");

    function renderQuizForm() {
      const count = Object.keys(quizAnswers).length;
      quizArea.innerHTML = `
        ${topic.quiz.map((q, idx) => `
          <div class="q-card">
            <span style="font-size:12px;font-weight:800;color:var(--cyan);">QUESTION ${idx + 1} OF 5 · 1 MARK</span>
            <div class="q-title">${escapeHtml(q.question)}</div>
            <div class="option-list">
              ${q.options.map((opt, oi) => `
                <button type="button" class="option-btn ${quizAnswers[q.id] === oi ? "selected" : ""}" data-qid="${q.id}" data-oi="${oi}">
                  <span class="option-key">${letters[oi]}</span>
                  <span>${escapeHtml(opt)}</span>
                </button>
              `).join("")}
            </div>
          </div>
        `).join("")}
        <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-top:12px;">
          <span style="font-size:13.5px;color:var(--text-dim);">${count}/5 answered · Previous best: <strong>${topic.progress.best_score}/5</strong> (${topic.progress.attempts} attempts)</span>
          <button class="btn btn-primary" id="submit-topic-quiz-btn" ${count < 5 ? "disabled" : ""}>Submit 5-Question Assessment</button>
        </div>
      `;

      quizArea.querySelectorAll(".option-btn").forEach((b) => {
        b.onclick = () => {
          quizAnswers[Number(b.dataset.qid)] = Number(b.dataset.oi);
          renderQuizForm();
        };
      });

      const subBtn = document.getElementById("submit-topic-quiz-btn");
      if (subBtn) {
        subBtn.onclick = async () => {
          subBtn.disabled = true;
          subBtn.textContent = "Grading...";
          try {
            const payload = {};
            Object.entries(quizAnswers).forEach(([k, v]) => { payload[String(k)] = v; });
            const res = await window.API.submitTopicAssessment(topic.id, payload);
            topic.progress.best_score = res.best_score;
            topic.progress.attempts += 1;
            if (res.passed) topic.progress.completed = true;
            toast(res.message, res.passed ? "success" : "error");
            renderQuizResult(res);
          } catch (err) {
            toast(err.message, "error");
            subBtn.disabled = false;
            subBtn.textContent = "Submit 5-Question Assessment";
          }
        };
      }
    }

    function renderQuizResult(res) {
      quizArea.innerHTML = `
        <div class="card" style="text-align:center;margin-bottom:18px;border-color:${res.passed ? "rgba(16,185,129,0.6)" : "rgba(244,63,94,0.6)"};background:${res.passed ? "rgba(16,185,129,0.08)" : "rgba(244,63,94,0.08)"};">
          <div style="font-size:13px;font-weight:800;color:${res.passed ? "var(--emerald)" : "var(--rose)"};">${res.passed ? "✓ ASSESSMENT PASSED" : "✗ BELOW PASS MARK (NEED 3/5)"}</div>
          <div style="font-size:40px;font-weight:900;margin:6px 0;">${res.score} / 5</div>
          <p style="color:#e2e8f0;max-width:540px;margin:0 auto 16px;">${escapeHtml(res.message)}</p>
          <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap;">
            <button class="btn btn-secondary" id="retake-quiz-btn">Retake Assessment</button>
            ${res.unlocked_next ? `<button class="btn btn-emerald" id="go-unlocked-btn">Unlock & Open Topic ${res.unlocked_next.id}: ${escapeHtml(res.unlocked_next.title)} →</button>` : ""}
          </div>
        </div>
        ${res.breakdown.map((b, idx) => `
          <div class="q-card ${b.is_correct ? "correct" : "wrong"}">
            <div style="font-size:12px;font-weight:800;color:${b.is_correct ? "var(--emerald)" : "var(--rose)"};">Q${idx + 1} · ${b.is_correct ? "CORRECT (+1)" : "INCORRECT (0)"}</div>
            <div class="q-title">${escapeHtml(b.question)}</div>
            <div style="font-size:13px;color:var(--text-dim);">
              Your answer: <strong style="color:${b.is_correct ? "#6ee7b7" : "#fda4af"};">${letters[b.selected_index]}) ${escapeHtml(b.options[b.selected_index])}</strong>
              ${!b.is_correct ? `<br/>Correct answer: <strong style="color:#6ee7b7;">${letters[b.correct_index]}) ${escapeHtml(b.options[b.correct_index])}</strong>` : ""}
            </div>
            <div class="explain-box">${escapeHtml(b.explanation)}</div>
          </div>
        `).join("")}
      `;
      document.getElementById("retake-quiz-btn").onclick = () => {
        Object.keys(quizAnswers).forEach((k) => delete quizAnswers[k]);
        renderQuizForm();
      };
      const goNext = document.getElementById("go-unlocked-btn");
      if (goNext) goNext.onclick = () => window.App.openLesson(res.unlocked_next.id);
    }

    renderQuizForm();
  }

  window.LessonView = { renderLesson };
})();
