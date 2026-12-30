/* SQL VISION — Daily Streak System & Activity Calendar */
(function () {
  const { destroyCharts, destroyScene, escapeHtml, toast } = window.AppState;

  async function renderStreak(container) {
    destroyCharts();
    destroyScene();
    const now = new Date();
    let viewYear = now.getFullYear();
    let viewMonth = now.getMonth() + 1;

    async function load() {
      container.innerHTML = `<div class="loading-state"><div class="spinner"></div><span>Loading your learning streak calendar...</span></div>`;
      let data;
      try {
        data = await window.API.getStreak(viewYear, viewMonth);
      } catch (err) {
        toast(err.message, "error");
        return;
      }

      const byDay = {};
      data.activities.forEach((a) => {
        const d = Number(String(a.activity_date).slice(8, 10));
        byDay[d] = a;
      });

      const firstDow = new Date(viewYear, viewMonth - 1, 1).getDay();
      const daysInMonth = new Date(viewYear, viewMonth, 0).getDate();
      const todayIso = new Date().toISOString().slice(0, 10);

      let cells = "";
      for (let i = 0; i < firstDow; i++) cells += `<div class="cal-cell empty"></div>`;
      for (let d = 1; d <= daysInMonth; d++) {
        const ds = `${viewYear}-${String(viewMonth).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
        const act = byDay[d];
        const score = act ? (act.lessons_viewed + act.queries_run + act.assessments_taken * 2) : 0;
        const levelCls = score >= 6 ? "active-3" : score >= 3 ? "active-2" : act ? "active-1" : "";
        const isToday = ds === todayIso ? "today" : "";
        const tip = act
          ? `${ds}: ${act.lessons_viewed} lessons, ${act.queries_run} queries, ${act.assessments_taken} quizzes, ${Math.round(act.minutes_spent)} min`
          : `${ds}: No activity recorded`;
        cells += `<div class="cal-cell ${levelCls} ${isToday}" title="${escapeHtml(tip)}"><span>${d}</span>${act ? `<span class="cal-flame">🔥</span>` : ""}</div>`;
      }

      container.innerHTML = `
        <div class="page-header">
          <div>
            <h1>Daily Learning Streak</h1>
            <p>${escapeHtml(data.encouragement)}</p>
          </div>
          <div style="display:flex;gap:8px;align-items:center;">
            <button class="btn btn-secondary btn-sm" id="cal-prev">← Prev</button>
            <strong style="min-width:130px;text-align:center;">${escapeHtml(data.month_name)} ${data.year}</strong>
            <button class="btn btn-secondary btn-sm" id="cal-next">Next →</button>
          </div>
        </div>

        <div class="kpi-grid" style="grid-template-columns:repeat(3,1fr);">
          <div class="kpi-card" style="--kpi-color:#f59e0b;">
            <div class="kpi-label">Current Streak</div>
            <div class="kpi-value">🔥 ${data.current_streak} <span style="font-size:18px;color:var(--text-dim);">days</span></div>
            <div class="kpi-sub">Keep learning tomorrow to grow it!</div>
          </div>
          <div class="kpi-card" style="--kpi-color:#10b981;">
            <div class="kpi-label">Longest Streak</div>
            <div class="kpi-value">🏆 ${data.longest_streak} <span style="font-size:18px;color:var(--text-dim);">days</span></div>
            <div class="kpi-sub">Your all-time personal best</div>
          </div>
          <div class="kpi-card" style="--kpi-color:#22d3ee;">
            <div class="kpi-label">Total Active Days</div>
            <div class="kpi-value">${data.total_active_days}</div>
            <div class="kpi-sub">Days with logged SQL learning</div>
          </div>
        </div>

        <div class="grid-dash">
          <div class="card">
            <div class="card-title"><span>${escapeHtml(data.month_name)} ${data.year} Activity Calendar</span></div>
            <div class="calendar-grid">
              ${["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].map((wd) => `<div class="cal-head">${wd}</div>`).join("")}
              ${cells}
            </div>
            <div style="display:flex;gap:14px;align-items:center;margin-top:16px;font-size:12px;color:var(--text-dim);">
              <span>Legend:</span>
              <span style="display:inline-flex;align-items:center;gap:5px;"><span style="width:14px;height:14px;border-radius:4px;background:rgba(16,185,129,0.22);border:1px solid rgba(16,185,129,0.5);"></span>Light</span>
              <span style="display:inline-flex;align-items:center;gap:5px;"><span style="width:14px;height:14px;border-radius:4px;background:rgba(16,185,129,0.42);border:1px solid rgba(16,185,129,0.8);"></span>Active</span>
              <span style="display:inline-flex;align-items:center;gap:5px;"><span style="width:14px;height:14px;border-radius:4px;background:linear-gradient(135deg,rgba(16,185,129,0.7),rgba(34,211,238,0.65));"></span>Intense</span>
            </div>
          </div>

          <div class="card">
            <div class="card-title"><span>Streak Milestones</span></div>
            <div style="display:flex;flex-direction:column;gap:12px;">
              ${data.milestones.map((m) => `
                <div style="display:flex;align-items:center;justify-content:space-between;padding:13px 14px;border-radius:12px;background:rgba(5,10,20,0.56);border:1px solid ${m.unlocked ? "rgba(16,185,129,0.5)" : "var(--border)"};">
                  <div>
                    <div style="font-weight:700;font-size:14.5px;">${m.unlocked ? "🏅" : "🔒"} ${escapeHtml(m.title)}</div>
                    <div style="font-size:12px;color:var(--text-dim);">${m.days}-day learning streak</div>
                  </div>
                  <span class="badge ${m.unlocked ? "badge-beginner" : "badge-locked"}">${m.unlocked ? "Achieved" : `${Math.max(0, m.days - data.longest_streak)}d left`}</span>
                </div>
              `).join("")}
            </div>
          </div>
        </div>
      `;

      document.getElementById("cal-prev").onclick = () => {
        viewMonth -= 1;
        if (viewMonth < 1) { viewMonth = 12; viewYear -= 1; }
        load();
      };
      document.getElementById("cal-next").onclick = () => {
        viewMonth += 1;
        if (viewMonth > 12) { viewMonth = 1; viewYear += 1; }
        load();
      };
    }

    load();
  }

  window.StreakView = { renderStreak };
})();
