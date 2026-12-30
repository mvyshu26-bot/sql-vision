/* SQL VISION — API Fetch Wrapper */
(function () {
  const TOKEN_KEY = "sql_vision_token";

  function getToken() {
    try { return localStorage.getItem(TOKEN_KEY) || ""; } catch { return ""; }
  }

  function setToken(token) {
    try {
      if (token) localStorage.setItem(TOKEN_KEY, token);
      else localStorage.removeItem(TOKEN_KEY);
    } catch {}
  }

  async function request(path, options = {}) {
    const headers = Object.assign({ "Content-Type": "application/json" }, options.headers || {});
    const token = getToken();
    if (token) headers.Authorization = `Bearer ${token}`;

    const res = await fetch(path, {
      method: options.method || "GET",
      headers,
      body: options.body ? JSON.stringify(options.body) : undefined,
      credentials: "same-origin",
    });

    let data = {};
    try { data = await res.json(); } catch {}

    if (!res.ok) {
      const msg = data.detail || data.error || `Request failed (${res.status})`;
      const err = new Error(msg);
      err.status = res.status;
      throw err;
    }
    return data;
  }

  window.API = {
    getToken,
    setToken,
    health: () => request("/api/health"),
    register: (payload) => request("/api/auth/register", { method: "POST", body: payload }),
    login: (payload) => request("/api/auth/login", { method: "POST", body: payload }),
    logout: () => request("/api/auth/logout", { method: "POST" }),
    me: () => request("/api/auth/me"),
    getInitialAssessment: () => request("/api/assessment/initial"),
    submitInitialAssessment: (answers) => request("/api/assessment/initial/submit", { method: "POST", body: { answers } }),
    getDashboard: () => request("/api/dashboard"),
    getTopics: () => request("/api/topics"),
    getTopic: (id) => request(`/api/topics/${id}`),
    submitTopicAssessment: (id, answers) => request(`/api/topics/${id}/assessment`, { method: "POST", body: { answers } }),
    getSchema: () => request("/api/practice/schema"),
    runQuery: (sql, topicId = null) => request("/api/practice/run", { method: "POST", body: { sql, topic_id: topicId } }),
    getQueryHistory: () => request("/api/practice/history"),
    getStreak: (year, month) => request(`/api/streak?year=${year}&month=${month}`),
    getProgress: () => request("/api/progress"),
    heartbeat: (seconds, topicId = null) => request("/api/tracking/heartbeat", { method: "POST", body: { seconds, topic_id: topicId } }),
  };
})();
