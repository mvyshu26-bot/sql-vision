/* SQL VISION — Full 20-Topic Course Catalog View */
(function () {
  const { destroyCharts, destroyScene, escapeHtml, levelBadgeClass, toast } = window.AppState;

  async function renderCourses(container) {
    destroyCharts();
    destroyScene();
    container.innerHTML = `<div class="loading-state"><div class="spinner"></div><span>Loading 20 SQL 3D topics...</span></div>`;

    let data;
    try {
      data = await window.API.getTopics();
    } catch (err) {
      toast(err.message, "error");
      return;
    }

    let filter = "All";
    let search = "";

    function draw() {
      const filtered = data.topics.filter((t) => {
        const matchLvl = filter === "All" || t.level === filter || (filter === "Unlocked" && t.unlocked) || (filter === "Completed" && t.completed);
        const q = search.trim().toLowerCase();
        const matchSearch = !q || t.title.toLowerCase().includes(q) || t.tagline.toLowerCase().includes(q);
        return matchLvl && matchSearch;
      });

      container.innerHTML = `
        <div class="page-header">
          <div>
            <h1>SQL Course Curriculum (20 Topics)</h1>
            <p>Each topic features an interactive 3D visualization, step-by-step explanations, live SQL examples, and a 5-question mastery quiz.</p>
          </div>
          <input class="form-input" id="topic-search" type="search" placeholder="Search topics..." value="${escapeHtml(search)}" style="max-width:260px;" />
        </div>

        <div class="filter-bar">
          ${["All", "Beginner", "Intermediate", "Advanced", "Unlocked", "Completed"].map((f) => `
            <button class="filter-pill ${filter === f ? "active" : ""}" data-filter="${f}">${f}</button>
          `).join("")}
        </div>

        <div class="topics-grid">
          ${filtered.map((t) => {
            const cls = t.completed ? "unlocked completed" : t.unlocked ? "unlocked" : "locked";
            const statusBadge = t.completed
              ? (t.tested_out ? `<span class="badge badge-amber">★ Tested Out</span>` : `<span class="badge badge-beginner">✓ Completed</span>`)
              : t.unlocked
              ? `<span class="badge badge-intermediate">Unlocked</span>`
              : `<span class="badge badge-locked">🔒 Locked</span>`;
            return `
              <div class="topic-card ${cls}" data-id="${t.id}" data-unlocked="${t.unlocked ? 1 : 0}">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <span class="topic-num">TOPIC ${String(t.id).padStart(2, "0")}</span>
                  <div style="display:flex;gap:6px;">
                    <span class="badge ${levelBadgeClass(t.level)}">${escapeHtml(t.level)}</span>
                    ${statusBadge}
                  </div>
                </div>
                <h3>${escapeHtml(t.title)}</h3>
                <p>${escapeHtml(t.tagline)}</p>
                <div class="topic-meta">
                  <span>⏱ ${t.duration_minutes} min · 3D Lab</span>
                  <span>${t.attempts > 0 ? `Best: <strong style="color:${t.best_score >= 3 ? "var(--emerald)" : "var(--rose)"};">${t.best_score}/5</strong>` : "Quiz: 5 marks"}</span>
                </div>
              </div>
            `;
          }).join("")}
        </div>
      `;

      container.querySelectorAll(".filter-pill").forEach((pill) => {
        pill.onclick = () => { filter = pill.dataset.filter; draw(); };
      });
      const searchEl = document.getElementById("topic-search");
      searchEl.oninput = (e) => { search = e.target.value; draw(); };
      searchEl.focus();
      searchEl.setSelectionRange(search.length, search.length);

      container.querySelectorAll(".topic-card").forEach((card) => {
        card.onclick = () => {
          if (card.dataset.unlocked === "1") {
            window.App.openLesson(Number(card.dataset.id));
          } else {
            toast("Score at least 3/5 on the previous topic's assessment to unlock this lesson.", "error");
          }
        };
      });
    }

    draw();
  }

  window.CoursesView = { renderCourses };
})();
