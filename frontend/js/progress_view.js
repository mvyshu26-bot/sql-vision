/* SQL VISION — Comprehensive Learning Progress & Analytics View */
(function () {
  const { State, destroyCharts, destroyScene, escapeHtml, formatDuration, levelBadgeClass, toast } = window.AppState;

  async function renderProgress(container) {
    destroyCharts();
    destroyScene();
    container.innerHTML = `<div class="loading-state"><div class="spinner"></div><span>Analyzing your SQL learning progress...</span></div>`;

    let data;
    try {
      data = await window.API.getProgress();
    } catch (err) {
      toast(err.message, "error");
      return;
    }

    const levels = ["Beginner", "Intermediate", "Advanced"].map((lvl) => {
      const list = data.topics.filter((t) => t.level === lvl);
      const done = list.filter((t) => t.completed).length;
      return { lvl, done, total: list.length };
    });

    container.innerHTML = `
      <div class="page-header">
        <div>
          <h1>Learning Progress & Analytics</h1>
          <p>Complete breakdown of your topics, locked/unlocked status, time spent, and assessment history.</p>
        </div>
        <span class="badge ${levelBadgeClass(data.user.current_level)}" style="font-size:13px;padding:6px 14px;">Level: ${escapeHtml(data.user.current_level)}</span>
      </div>

      <div class="kpi-grid">
        <div class="kpi-card" style="--kpi-color:#22d3ee;">
          <div class="kpi-label">Overall Completion</div>
          <div class="kpi-value">${data.completion_percentage}%</div>
          <div class="progress-bar" style="margin-top:8px;"><div class="progress-fill" style="width:${data.completion_percentage}%"></div></div>
        </div>
        <div class="kpi-card" style="--kpi-color:#10b981;">
          <div class="kpi-label">Completed / Pending</div>
          <div class="kpi-value">${data.completed_count} <span style="font-size:18px;color:var(--text-muted);">/ ${data.pending_count}</span></div>
          <div class="kpi-sub">Out of ${data.total_topics} SQL topics</div>
        </div>
        <div class="kpi-card" style="--kpi-color:#f59e0b;">
          <div class="kpi-label">Unlocked / Locked</div>
          <div class="kpi-value">${data.unlocked_count} <span style="font-size:18px;color:var(--text-muted);">/ ${data.locked_count}</span></div>
          <div class="kpi-sub">Pass quizzes (3/5) to unlock more</div>
        </div>
        <div class="kpi-card" style="--kpi-color:#6366f1;">
          <div class="kpi-label">Time Spent Learning</div>
          <div class="kpi-value">${formatDuration(data.total_learning_seconds)}</div>
          <div class="kpi-sub">Auto-tracked while studying</div>
        </div>
      </div>

      <div class="grid-2" style="margin-bottom:22px;">
        <div class="card">
          <div class="card-title"><span>Completion by Difficulty Level</span></div>
          <div class="chart-box"><canvas id="prog-level-chart"></canvas></div>
        </div>
        <div class="card">
          <div class="card-title"><span>Assessment Attempt History</span></div>
          ${data.attempts.length ? `
            <div class="table-wrap" style="max-height:240px;overflow-y:auto;">
              <table class="data-table">
                <thead><tr><th>Topic</th><th>Score</th><th>Result</th><th>Date</th></tr></thead>
                <tbody>
                  ${data.attempts.map((a) => `
                    <tr>
                      <td>#${a.topic_id} ${escapeHtml(a.topic_title)}</td>
                      <td><strong>${a.score}/5</strong></td>
                      <td>${a.passed ? `<span class="badge badge-beginner">Passed</span>` : `<span class="badge badge-rose">Retake</span>`}</td>
                      <td style="color:var(--text-muted);font-size:12px;">${escapeHtml(String(a.created_at).slice(0, 16))}</td>
                    </tr>
                  `).join("")}
                </tbody>
              </table>
            </div>
          ` : `<p style="color:var(--text-dim);padding:40px 10px;text-align:center;">No topic quiz attempts recorded yet.</p>`}
        </div>
      </div>

      <div class="card">
        <div class="card-title"><span>All 20 Topics Status Matrix</span></div>
        <div class="table-wrap">
          <table class="data-table">
            <thead><tr><th>#</th><th>Topic</th><th>Level</th><th>Status</th><th>Best Score</th><th>Attempts</th><th>Time Spent</th><th>Action</th></tr></thead>
            <tbody>
              ${data.topics.map((t) => `
                <tr>
                  <td>${t.id}</td>
                  <td><strong>${escapeHtml(t.title)}</strong></td>
                  <td><span class="badge ${levelBadgeClass(t.level)}">${escapeHtml(t.level)}</span></td>
                  <td>${t.completed ? (t.tested_out ? `<span class="badge badge-amber">Tested Out</span>` : `<span class="badge badge-beginner">Completed</span>`) : t.unlocked ? `<span class="badge badge-intermediate">Unlocked</span>` : `<span class="badge badge-locked">🔒 Locked</span>`}</td>
                  <td>${t.attempts > 0 ? `${t.best_score}/5` : "—"}</td>
                  <td>${t.attempts}</td>
                  <td>${formatDuration(t.time_spent_seconds)}</td>
                  <td>${t.unlocked ? `<button class="btn btn-secondary btn-sm prog-open-btn" data-id="${t.id}">Open</button>` : `<span style="color:var(--text-muted);font-size:12px;">Locked</span>`}</td>
                </tr>
              `).join("")}
            </tbody>
          </table>
        </div>
      </div>
    `;

    container.querySelectorAll(".prog-open-btn").forEach((b) => {
      b.onclick = () => window.App.openLesson(Number(b.dataset.id));
    });

    if (window.Chart) {
      const ctx = document.getElementById("prog-level-chart");
      State.activeCharts.push(new Chart(ctx, {
        type: "bar",
        data: {
          labels: levels.map((l) => l.lvl),
          datasets: [
            { label: "Completed", data: levels.map((l) => l.done), backgroundColor: "rgba(16,185,129,0.78)", borderRadius: 6 },
            { label: "Remaining", data: levels.map((l) => l.total - l.done), backgroundColor: "rgba(51,65,85,0.65)", borderRadius: 6 },
          ],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: { x: { stacked: true }, y: { stacked: true, beginAtZero: true } },
          plugins: { legend: { position: "bottom" } },
        },
      }));
    }
  }

  window.ProgressView = { renderProgress };
})();
