/* SQL VISION — Student Dashboard with Chart.js Analytics */
(function () {
  const { State, destroyCharts, destroyScene, escapeHtml, formatDuration, levelBadgeClass, toast } = window.AppState;

  async function renderDashboard(container) {
    destroyCharts();
    destroyScene();
    container.innerHTML = `<div class="loading-state"><div class="spinner"></div><span>Loading your personalized dashboard...</span></div>`;

    let data;
    try {
      data = await window.API.getDashboard();
    } catch (err) {
      toast(err.message, "error");
      container.innerHTML = `<div class="form-error">${escapeHtml(err.message)}</div>`;
      return;
    }

    State.user = data.user;
    State.appDbLabel = data.app_db.label;
    const u = data.user;
    const cur = data.current_topic;

    container.innerHTML = `
      <div class="page-header">
        <div>
          <h1>Welcome back, ${escapeHtml(u.name.split(" ")[0])} 👋</h1>
          <p>Your personalized 3D SQL learning command center · Current level: <strong style="color:var(--cyan);">${escapeHtml(u.current_level)}</strong></p>
        </div>
        <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;">
          <span class="db-chip"><span class="dot"></span>${escapeHtml(data.practice_db)} Practice DB</span>
          <button class="btn btn-secondary btn-sm" id="dash-retake-init">Retake Placement</button>
          <button class="btn btn-primary btn-sm" id="dash-open-playground">SQL Sandbox</button>
        </div>
      </div>

      <div class="kpi-grid">
        <div class="kpi-card" style="--kpi-color:#22d3ee;">
          <div class="kpi-label">Course Completion</div>
          <div class="kpi-value">${data.completion_percentage}%</div>
          <div class="progress-bar" style="margin:8px 0 6px;"><div class="progress-fill" style="width:${data.completion_percentage}%"></div></div>
          <div class="kpi-sub">${data.completed_lessons} of ${data.total_lessons} topics done</div>
        </div>
        <div class="kpi-card" style="--kpi-color:#10b981;">
          <div class="kpi-label">Completed / Remaining</div>
          <div class="kpi-value">${data.completed_lessons} <span style="font-size:18px;color:var(--text-muted);">/ ${data.remaining_lessons}</span></div>
          <div class="kpi-sub">Remaining topics to master</div>
        </div>
        <div class="kpi-card" style="--kpi-color:#f59e0b;">
          <div class="kpi-label">Daily Learning Streak</div>
          <div class="kpi-value">🔥 ${u.current_streak} <span style="font-size:16px;font-weight:600;color:var(--text-dim);">days</span></div>
          <div class="kpi-sub">Longest streak: ${u.longest_streak} days</div>
        </div>
        <div class="kpi-card" style="--kpi-color:#6366f1;">
          <div class="kpi-label">Initial Assessment</div>
          <div class="kpi-value">${u.initial_percentage !== null ? `${u.initial_percentage.toFixed(0)}%` : "—"}</div>
          <div class="kpi-sub">${u.initial_score !== null ? `${u.initial_score}/15 · ${u.current_level} path` : "Not taken yet"}</div>
        </div>
      </div>

      <div class="current-topic-hero">
        <div>
          <div style="display:flex;gap:8px;align-items:center;">
            <span class="badge ${levelBadgeClass(cur.level)}">${escapeHtml(cur.level)}</span>
            <span class="badge badge-amber">CURRENT TOPIC · #${cur.id}</span>
          </div>
          <h2>${escapeHtml(cur.title)}</h2>
          <p>${escapeHtml(cur.tagline)}</p>
        </div>
        <button class="btn btn-primary" id="continue-topic-btn">Open 3D Lesson →</button>
      </div>

      <div class="grid-dash">
        <div class="card">
          <div class="card-title">
            <span>Weekly Learning Activity</span>
            <span style="font-size:12px;color:var(--text-dim);font-weight:500;">${formatDuration(u.total_learning_seconds)} total time · ${data.queries_run_total} queries run</span>
          </div>
          <div class="chart-box"><canvas id="chart-weekly"></canvas></div>
        </div>
        <div class="card">
          <div class="card-title"><span>Overall Course Progress</span></div>
          <div class="chart-box"><canvas id="chart-completion"></canvas></div>
        </div>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="card-title">
            <span>Topic Assessment Scores</span>
            <span style="font-size:12px;color:var(--text-dim);font-weight:500;">Pass mark: 3 / 5</span>
          </div>
          ${data.topic_scores.length
            ? `<div class="chart-box"><canvas id="chart-scores"></canvas></div>`
            : `<div style="padding:36px 16px;text-align:center;color:var(--text-dim);font-size:14px;">Complete your first topic assessment to see your score chart here!</div>`
          }
        </div>
        <div class="card">
          <div class="card-title">
            <span>Upcoming Topics</span>
            <button class="btn btn-secondary btn-sm" id="dash-view-all">View All 20</button>
          </div>
          <div style="display:flex;flex-direction:column;gap:10px;">
            ${data.upcoming_topics.length ? data.upcoming_topics.map((t) => `
              <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 14px;border-radius:10px;background:rgba(5,10,20,0.52);border:1px solid var(--border);">
                <div>
                  <div style="font-size:11px;color:var(--cyan);font-weight:700;">TOPIC ${t.id} · ${escapeHtml(t.level.toUpperCase())}</div>
                  <div style="font-size:14.5px;font-weight:700;">${escapeHtml(t.title)}</div>
                  <div style="font-size:12px;color:var(--text-muted);">${t.duration_minutes} min · 3D lab + 5-Q quiz</div>
                </div>
                ${t.unlocked
                  ? `<button class="btn btn-secondary btn-sm open-upcoming-btn" data-id="${t.id}">Open</button>`
                  : `<span class="badge badge-locked">🔒 Locked</span>`
                }
              </div>
            `).join("") : `<p style="color:var(--emerald);padding:20px 0;text-align:center;">🎉 You've reached the final capstone topic!</p>`}
          </div>
        </div>
      </div>
    `;

    // Bind buttons
    document.getElementById("continue-topic-btn").onclick = () => window.App.openLesson(cur.id);
    document.getElementById("dash-open-playground").onclick = () => window.App.navigate("playground");
    document.getElementById("dash-view-all").onclick = () => window.App.navigate("courses");
    document.getElementById("dash-retake-init").onclick = () => window.AssessmentView.renderInitialAssessment();
    container.querySelectorAll(".open-upcoming-btn").forEach((b) => {
      b.onclick = () => window.App.openLesson(Number(b.dataset.id));
    });

    // Chart.js charts
    if (window.Chart) {
      Chart.defaults.color = "#94a3b8";
      Chart.defaults.borderColor = "rgba(148, 163, 184, 0.12)";

      const weeklyCtx = document.getElementById("chart-weekly");
      State.activeCharts.push(new Chart(weeklyCtx, {
        type: "bar",
        data: {
          labels: data.weekly_activity.map((d) => d.label),
          datasets: [
            {
              label: "Minutes Learned",
              data: data.weekly_activity.map((d) => d.minutes_spent),
              backgroundColor: "rgba(34, 211, 238, 0.7)",
              borderRadius: 6,
            },
            {
              label: "SQL Queries Run",
              data: data.weekly_activity.map((d) => d.queries_run),
              backgroundColor: "rgba(99, 102, 241, 0.7)",
              borderRadius: 6,
            },
          ],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { position: "bottom" } },
          scales: { y: { beginAtZero: true } },
        },
      }));

      const compCtx = document.getElementById("chart-completion");
      State.activeCharts.push(new Chart(compCtx, {
        type: "doughnut",
        data: {
          labels: ["Completed", "Remaining"],
          datasets: [{
            data: [data.completed_lessons, Math.max(data.remaining_lessons, 0)],
            backgroundColor: ["#10b981", "rgba(51, 65, 85, 0.55)"],
            borderColor: ["#059669", "rgba(148, 163, 184, 0.2)"],
            borderWidth: 2,
          }],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: "68%",
          plugins: { legend: { position: "bottom" } },
        },
      }));

      const scoresCtx = document.getElementById("chart-scores");
      if (scoresCtx && data.topic_scores.length) {
        State.activeCharts.push(new Chart(scoresCtx, {
          type: "bar",
          data: {
            labels: data.topic_scores.map((s) => `T${s.topic_id}`),
            datasets: [{
              label: "Best Score (/5)",
              data: data.topic_scores.map((s) => s.best_score),
              backgroundColor: data.topic_scores.map((s) => s.passed ? "rgba(16, 185, 129, 0.78)" : "rgba(244, 63, 94, 0.78)"),
              borderRadius: 6,
            }],
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { beginAtZero: true, max: 5, ticks: { stepSize: 1 } } },
            plugins: { legend: { display: false } },
          },
        }));
      }
    }
  }

  window.DashboardView = { renderDashboard };
})();
