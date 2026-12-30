/* SQL VISION — Shared State, Formatting & Toast Helpers */
(function () {
  const State = {
    user: null,
    appDbLabel: "",
    activeView: "dashboard",
    activeTopicId: null,
    activeSceneMgr: null,
    activeCharts: [],
  };

  function destroyCharts() {
    while (State.activeCharts.length) {
      try { State.activeCharts.pop().destroy(); } catch {}
    }
  }

  function destroyScene() {
    if (State.activeSceneMgr) {
      try { State.activeSceneMgr.dispose(); } catch {}
      State.activeSceneMgr = null;
    }
  }

  function toast(message, type = "info") {
    const container = document.getElementById("toast-container");
    if (!container) return;
    const el = document.createElement("div");
    el.className = `toast ${type}`;
    el.textContent = message;
    container.appendChild(el);
    setTimeout(() => {
      el.style.opacity = "0";
      el.style.transition = "opacity 0.25s";
      setTimeout(() => el.remove(), 260);
    }, 3600);
  }

  function escapeHtml(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function formatDuration(seconds) {
    const s = Math.max(0, Math.floor(seconds || 0));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    if (h > 0) return `${h}h ${m}m`;
    if (m > 0) return `${m}m`;
    return `${s}s`;
  }

  function levelBadgeClass(level) {
    if (level === "Advanced") return "badge-advanced";
    if (level === "Intermediate") return "badge-intermediate";
    return "badge-beginner";
  }

  function renderResultTable(res) {
    if (!res.ok) {
      return `<div class="form-error" style="margin-top:12px;">SQL Error: ${escapeHtml(res.error)}</div>`;
    }
    if (!res.columns || !res.columns.length) {
      return `<p style="color:var(--text-dim);margin-top:12px;">Query executed in ${res.execution_ms} ms with no returned columns.</p>`;
    }
    const header = res.columns.map((c) => `<th>${escapeHtml(c)}</th>`).join("");
    const rows = res.rows.map((r) => `<tr>${r.map((v) => `<td>${v === null ? '<span style="color:var(--text-muted);font-style:italic;">NULL</span>' : escapeHtml(v)}</td>`).join("")}</tr>`).join("");
    return `
      <div style="display:flex;justify-content:space-between;align-items:center;margin:12px 0 6px;font-size:12px;color:var(--text-dim);">
        <span>${res.row_count} row${res.row_count === 1 ? "" : "s"} returned${res.truncated ? " (capped at 200)" : ""}</span>
        <span>${res.execution_ms} ms · ${escapeHtml(res.engine || "")}</span>
      </div>
      <div class="table-wrap" style="max-height:300px;overflow-y:auto;">
        <table class="data-table"><thead><tr>${header}</tr></thead><tbody>${rows || `<tr><td colspan="${res.columns.length}" style="text-align:center;color:var(--text-muted);">No matching rows</td></tr>`}</tbody></table>
      </div>
    `;
  }

  window.AppState = {
    State,
    destroyCharts,
    destroyScene,
    toast,
    escapeHtml,
    formatDuration,
    levelBadgeClass,
    renderResultTable,
  };
})();
