/* SQL VISION — Dedicated Interactive SQL Practice Sandbox */
(function () {
  const { destroyCharts, destroyScene, escapeHtml, toast, renderResultTable } = window.AppState;

  const PRESETS = [
    { label: "All Employees", sql: "SELECT emp_id, full_name, job_title, salary FROM employees ORDER BY salary DESC;" },
    { label: "Dept Payroll (JOIN)", sql: "SELECT d.dept_name, COUNT(e.emp_id) AS headcount, SUM(e.salary) AS payroll\nFROM departments d\nLEFT JOIN employees e ON d.dept_id = e.dept_id\nGROUP BY d.dept_id, d.dept_name\nORDER BY payroll DESC;" },
    { label: "Window Ranking", sql: "SELECT full_name, dept_id, salary,\n       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS dept_rank\nFROM employees;" },
    { label: "Customer Revenue", sql: "SELECT c.company_name, c.segment, SUM(o.amount) AS total_spent\nFROM customers c\nJOIN orders o ON c.customer_id = o.customer_id\nWHERE o.status = 'Completed'\nGROUP BY c.customer_id, c.company_name, c.segment\nORDER BY total_spent DESC;" },
  ];

  async function renderPlayground(container) {
    destroyCharts();
    destroyScene();
    container.innerHTML = `<div class="loading-state"><div class="spinner"></div><span>Opening SQL Practice Sandbox...</span></div>`;

    let schema, histData;
    try {
      [schema, histData] = await Promise.all([window.API.getSchema(), window.API.getQueryHistory()]);
    } catch (err) {
      toast(err.message, "error");
      return;
    }

    container.innerHTML = `
      <div class="page-header">
        <div>
          <h1>Interactive SQL Playground</h1>
          <p>Write and run live read-only SQL queries against the pre-seeded corporate database. Every query adds to your daily streak!</p>
        </div>
        <span class="db-chip"><span class="dot"></span>${escapeHtml(schema.engine)} Sandbox</span>
      </div>

      <div class="playground-grid">
        <div class="card" style="padding:14px;max-height:700px;overflow-y:auto;">
          <div class="card-title" style="margin-bottom:10px;"><span>Database Schema</span></div>
          ${schema.tables.map((t) => `
            <div class="schema-table-card">
              <h4 data-table="${escapeHtml(t.table)}">▦ ${escapeHtml(t.table)}</h4>
              ${t.columns.map((c) => `
                <div class="schema-col">
                  <span>${escapeHtml(c.name)} ${c.key ? `<strong style="color:var(--amber);">[${escapeHtml(c.key.split(" ")[0])}]</strong>` : ""}</span>
                  <span style="color:var(--text-muted);">${escapeHtml(c.type)}</span>
                </div>
              `).join("")}
            </div>
          `).join("")}
        </div>

        <div style="display:flex;flex-direction:column;gap:18px;min-width:0;">
          <div class="card">
            <div class="card-title">
              <span>Query Editor</span>
              <div style="display:flex;gap:6px;flex-wrap:wrap;">
                ${PRESETS.map((p, i) => `<button class="btn btn-secondary btn-sm preset-btn" data-idx="${i}">${escapeHtml(p.label)}</button>`).join("")}
              </div>
            </div>
            <textarea class="sql-editor" id="pg-sql" style="min-height:170px;" spellcheck="false">${escapeHtml(PRESETS[1].sql)}</textarea>
            <div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;">
              <span style="font-size:12px;color:var(--text-muted);">Tip: Press <code>Ctrl + Enter</code> to execute</span>
              <button class="btn btn-primary" id="pg-run-btn">▶ Run Query</button>
            </div>
            <div id="pg-result"></div>
          </div>

          <div class="card">
            <div class="card-title"><span>Recent Query History</span></div>
            <div id="pg-history"></div>
          </div>
        </div>
      </div>
    `;

    const sqlEl = document.getElementById("pg-sql");
    const resEl = document.getElementById("pg-result");
    const histEl = document.getElementById("pg-history");

    function drawHistory(rows) {
      if (!rows.length) {
        histEl.innerHTML = `<p style="color:var(--text-dim);font-size:13.5px;">No queries executed yet. Run your first query above!</p>`;
        return;
      }
      histEl.innerHTML = `
        <div class="table-wrap">
          <table class="data-table">
            <thead><tr><th>Status</th><th>Query</th><th>Rows</th><th>Time</th><th></th></tr></thead>
            <tbody>
              ${rows.slice(0, 12).map((h, i) => `
                <tr>
                  <td>${h.succeeded ? `<span class="badge badge-beginner">OK</span>` : `<span class="badge badge-rose">ERR</span>`}</td>
                  <td style="font-family:var(--mono);font-size:12px;max-width:380px;overflow:hidden;text-overflow:ellipsis;">${escapeHtml(h.query_text)}</td>
                  <td>${h.rows_returned}</td>
                  <td>${h.execution_ms} ms</td>
                  <td><button class="btn btn-secondary btn-sm load-hist-btn" data-sql="${escapeHtml(h.query_text)}">Load</button></td>
                </tr>
              `).join("")}
            </tbody>
          </table>
        </div>
      `;
      histEl.querySelectorAll(".load-hist-btn").forEach((b) => {
        b.onclick = () => { sqlEl.value = b.dataset.sql; sqlEl.focus(); };
      });
    }

    drawHistory(histData.history);

    async function execute() {
      const sql = sqlEl.value.trim();
      if (!sql) return;
      resEl.innerHTML = `<p style="color:var(--text-dim);margin-top:12px;">Running query...</p>`;
      try {
        const res = await window.API.runQuery(sql);
        resEl.innerHTML = renderResultTable(res);
        const h = await window.API.getQueryHistory();
        drawHistory(h.history);
      } catch (err) {
        resEl.innerHTML = `<div class="form-error" style="margin-top:12px;">${escapeHtml(err.message)}</div>`;
      }
    }

    document.getElementById("pg-run-btn").onclick = execute;
    sqlEl.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        execute();
      }
    });
    container.querySelectorAll(".preset-btn").forEach((b) => {
      b.onclick = () => { sqlEl.value = PRESETS[Number(b.dataset.idx)].sql; execute(); };
    });
    container.querySelectorAll("[data-table]").forEach((h) => {
      h.onclick = () => { sqlEl.value = `SELECT * FROM ${h.dataset.table} LIMIT 20;`; execute(); };
    });
  }

  window.PlaygroundView = { renderPlayground };
})();
