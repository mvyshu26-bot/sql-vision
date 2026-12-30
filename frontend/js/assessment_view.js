/* SQL VISION — Initial 15-Question SQL Knowledge Assessment */
(function () {
  const { State, escapeHtml, toast, levelBadgeClass, destroyScene } = window.AppState;

  async function renderInitialAssessment() {
    destroyScene();
    const app = document.getElementById("app");
    app.innerHTML = `<div class="loading-state"><div class="spinner"></div><span>Loading your 15-question SQL placement assessment...</span></div>`;

    let data;
    try {
      data = await window.API.getInitialAssessment();
    } catch (err) {
      toast(err.message, "error");
      return;
    }

    const questions = data.questions;
    const answers = {};
    const letters = ["A", "B", "C", "D"];

    function renderForm() {
      const answeredCount = Object.keys(answers).length;
      const pct = Math.round((answeredCount / questions.length) * 100);

      app.innerHTML = `
        <div class="assessment-shell">
          <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:14px;margin-bottom:22px;">
            <div>
              <div class="brand-mark" style="margin-bottom:10px;">
                <div class="brand-cube">SV</div>
                <span>SQL VISION</span>
              </div>
              <h1 style="font-size:28px;font-weight:800;">Initial SQL Knowledge Assessment</h1>
              <p style="color:var(--text-dim);margin-top:4px;">Answer 15 questions so we can recommend the right starting level. Score <strong>&gt; 60%</strong> to unlock Intermediate/Advanced topics, or start fresh at Beginner.</p>
            </div>
            <div class="card" style="padding:14px 18px;min-width:190px;">
              <div style="font-size:12px;color:var(--text-dim);font-weight:600;">PROGRESS</div>
              <div style="font-size:22px;font-weight:800;margin:2px 0 6px;">${answeredCount} / ${questions.length}</div>
              <div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div>
            </div>
          </div>

          <div id="initial-questions">
            ${questions.map((q, idx) => `
              <div class="q-card" data-qid="${q.id}">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <span style="font-size:12px;font-weight:800;color:var(--cyan);">QUESTION ${idx + 1} OF ${questions.length}</span>
                  <div style="display:flex;gap:6px;">
                    <span class="badge ${levelBadgeClass(q.level)}">${escapeHtml(q.level)}</span>
                    <span class="badge badge-locked">${escapeHtml(q.topic)}</span>
                  </div>
                </div>
                <div class="q-title">${escapeHtml(q.question)}</div>
                <div class="option-list">
                  ${q.options.map((opt, oi) => `
                    <button type="button" class="option-btn ${answers[q.id] === oi ? "selected" : ""}" data-qid="${q.id}" data-oi="${oi}">
                      <span class="option-key">${letters[oi]}</span>
                      <span>${escapeHtml(opt)}</span>
                    </button>
                  `).join("")}
                </div>
              </div>
            `).join("")}
          </div>

          <div class="card" style="display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;margin-top:20px;">
            <span style="color:var(--text-dim);font-size:14px;">${answeredCount < questions.length ? `Please answer the remaining ${questions.length - answeredCount} question(s) to submit.` : "All 15 questions answered — ready to calculate your level!"}</span>
            <button class="btn btn-primary" id="submit-initial-btn" ${answeredCount < questions.length ? "disabled" : ""}>Submit Assessment & Get Learning Path</button>
          </div>
        </div>
      `;

      app.querySelectorAll(".option-btn").forEach((btn) => {
        btn.onclick = () => {
          const qid = Number(btn.dataset.qid);
          const oi = Number(btn.dataset.oi);
          answers[qid] = oi;
          renderForm();
        };
      });

      const submitBtn = document.getElementById("submit-initial-btn");
      if (submitBtn) {
        submitBtn.onclick = async () => {
          submitBtn.disabled = true;
          submitBtn.textContent = "Grading...";
          try {
            const payload = {};
            Object.entries(answers).forEach(([k, v]) => { payload[String(k)] = v; });
            const result = await window.API.submitInitialAssessment(payload);
            State.user = result.user;
            renderResult(result);
          } catch (err) {
            toast(err.message, "error");
            submitBtn.disabled = false;
            submitBtn.textContent = "Submit Assessment & Get Learning Path";
          }
        };
      }
    }

    function renderResult(res) {
      const above60 = res.percentage > 60;
      const letters = ["A", "B", "C", "D"];
      app.innerHTML = `
        <div class="assessment-shell">
          <div class="card" style="text-align:center;padding:36px 28px;margin-bottom:24px;border-color:${above60 ? "rgba(34,211,238,0.5)" : "rgba(16,185,129,0.5)"};">
            <span class="badge ${levelBadgeClass(res.recommended_level)}" style="font-size:13px;padding:6px 14px;">Recommended Level: ${escapeHtml(res.recommended_level)}</span>
            <h1 style="font-size:48px;font-weight:900;margin:14px 0 4px;">${res.score} / ${res.total_questions} <span style="color:var(--cyan);">(${res.percentage.toFixed(1)}%)</span></h1>
            <p style="color:#cbd5e1;max-width:580px;margin:10px auto 22px;font-size:15px;">${escapeHtml(res.message)}</p>
            <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
              <button class="btn btn-primary" id="go-dashboard-btn">Go to My Dashboard →</button>
              <button class="btn btn-secondary" id="start-topic-btn">Open Topic ${res.start_topic.id}: ${escapeHtml(res.start_topic.title)}</button>
            </div>
          </div>

          <h2 style="font-size:19px;margin-bottom:14px;">Detailed Question Review</h2>
          ${res.breakdown.map((item, idx) => `
            <div class="q-card ${item.is_correct ? "correct" : "wrong"}">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="font-size:12px;font-weight:800;color:${item.is_correct ? "var(--emerald)" : "var(--rose)"};">Q${idx + 1} · ${item.is_correct ? "CORRECT (+1)" : "INCORRECT (0)"}</span>
                <span class="badge ${levelBadgeClass(item.level)}">${escapeHtml(item.level)}</span>
              </div>
              <div class="q-title">${escapeHtml(item.question)}</div>
              <div style="font-size:13px;color:var(--text-dim);">
                Your answer: <strong style="color:${item.is_correct ? "#6ee7b7" : "#fda4af"};">${letters[item.selected_index]}) ${escapeHtml(item.options[item.selected_index])}</strong>
                ${!item.is_correct ? `<br/>Correct answer: <strong style="color:#6ee7b7;">${letters[item.correct_index]}) ${escapeHtml(item.options[item.correct_index])}</strong>` : ""}
              </div>
              <div class="explain-box">${escapeHtml(item.explanation)}</div>
            </div>
          `).join("")}
        </div>
      `;

      document.getElementById("go-dashboard-btn").onclick = () => window.App.navigate("dashboard");
      document.getElementById("start-topic-btn").onclick = () => window.App.openLesson(res.start_topic.id);
    }

    renderForm();
  }

  window.AssessmentView = { renderInitialAssessment };
})();
