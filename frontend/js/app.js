/* SQL VISION — Application Bootstrap, Sidebar Shell & Heartbeat Timer */
(function () {
  const { State, destroyCharts, destroyScene, escapeHtml, toast } = window.AppState;
  let heartbeatTimer = null;

  function renderShell() {
    const u = State.user;
    const initials = (u.name || "S").split(/\s+/).map((w) => w[0]).join("").slice(0, 2).toUpperCase();
    const app = document.getElementById("app");
    app.innerHTML = `
      <div class="app-shell">
        <aside class="sidebar">
          <div class="brand-mark" style="padding:4px 6px;">
            <div class="brand-cube">SV</div>
            <span>SQL VISION</span>
          </div>
          <nav class="sidebar-nav">
            <button class="nav-item" data-view="dashboard"><span class="nav-icon">📊</span><span>Dashboard</span></button>
            <button class="nav-item" data-view="courses"><span class="nav-icon">🧊</span><span>3D Course (20)</span></button>
            <button class="nav-item" data-view="playground"><span class="nav-icon">💻</span><span>SQL Sandbox</span></button>
            <button class="nav-item" data-view="streak"><span class="nav-icon">🔥</span><span>Daily Streak</span></button>
            <button class="nav-item" data-view="progress"><span class="nav-icon">📈</span><span>Progress</span></button>
          </nav>
          <div class="sidebar-user">
            <div class="sidebar-user-top">
              <div class="avatar">${escapeHtml(initials)}</div>
              <div style="min-width:0;">
                <div class="sidebar-user-name">${escapeHtml(u.name)}</div>
                <div class="sidebar-user-level">${escapeHtml(u.current_level)} Learner</div>
              </div>
            </div>
            <button class="btn btn-secondary btn-sm btn-block" id="logout-btn">Sign Out</button>
          </div>
        </aside>
        <main class="main-area" id="main-content"></main>
      </div>
    `;

    app.querySelectorAll(".nav-item").forEach((btn) => {
      btn.onclick = () => navigate(btn.dataset.view);
    });
    document.getElementById("logout-btn").onclick = logout;
  }

  function setActiveNav(view) {
    document.querySelectorAll(".nav-item").forEach((el) => {
      el.classList.toggle("active", el.dataset.view === view || (view === "lesson" && el.dataset.view === "courses"));
    });
  }

  function startHeartbeat() {
    if (heartbeatTimer) clearInterval(heartbeatTimer);
    heartbeatTimer = setInterval(() => {
      if (State.user && document.visibilityState === "visible") {
        window.API.heartbeat(30, State.activeView === "lesson" ? State.activeTopicId : null).catch(() => {});
      }
    }, 30000);
  }

  function stopHeartbeat() {
    if (heartbeatTimer) {
      clearInterval(heartbeatTimer);
      heartbeatTimer = null;
    }
  }

  function ensureShell() {
    if (!document.getElementById("main-content")) {
      renderShell();
      startHeartbeat();
    }
    return document.getElementById("main-content");
  }

  function navigate(view) {
    State.activeView = view;
    State.activeTopicId = null;
    const main = ensureShell();
    setActiveNav(view);
    window.scrollTo({ top: 0, behavior: "instant" });

    if (view === "dashboard") window.DashboardView.renderDashboard(main);
    else if (view === "courses") window.CoursesView.renderCourses(main);
    else if (view === "playground") window.PlaygroundView.renderPlayground(main);
    else if (view === "streak") window.StreakView.renderStreak(main);
    else if (view === "progress") window.ProgressView.renderProgress(main);
  }

  function openLesson(topicId) {
    State.activeView = "lesson";
    State.activeTopicId = topicId;
    const main = ensureShell();
    setActiveNav("lesson");
    window.scrollTo({ top: 0, behavior: "instant" });
    window.LessonView.renderLesson(main, topicId);
  }

  function routeAfterAuth() {
    if (!State.user) {
      stopHeartbeat();
      destroyCharts();
      destroyScene();
      window.AuthView.renderAuthView("login");
      return;
    }
    if (!State.user.initial_assessment_completed) {
      stopHeartbeat();
      destroyCharts();
      destroyScene();
      window.AssessmentView.renderInitialAssessment();
      return;
    }
    navigate("dashboard");
  }

  async function logout() {
    try { await window.API.logout(); } catch {}
    window.API.setToken("");
    State.user = null;
    stopHeartbeat();
    destroyCharts();
    destroyScene();
    toast("Signed out safely.", "info");
    window.AuthView.renderAuthView("login");
  }

  async function boot() {
    if (!window.API.getToken()) {
      // Check HttpOnly cookie session too
      try {
        const res = await window.API.me();
        State.user = res.user;
        State.appDbLabel = res.app_db.label;
      } catch {
        State.user = null;
      }
    } else {
      try {
        const res = await window.API.me();
        State.user = res.user;
        State.appDbLabel = res.app_db.label;
      } catch {
        window.API.setToken("");
        State.user = null;
      }
    }
    routeAfterAuth();
  }

  window.App = { navigate, openLesson, routeAfterAuth, logout };
  window.addEventListener("DOMContentLoaded", boot);
})();
