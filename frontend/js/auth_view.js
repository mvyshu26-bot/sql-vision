/* SQL VISION — Login & Registration View with 3D Hero Canvas */
(function () {
  const { State, destroyScene, toast } = window.AppState;

  function renderAuthView(mode = "login") {
    destroyScene();
    const app = document.getElementById("app");
    const isLogin = mode === "login";

    app.innerHTML = `
      <div class="auth-wrapper">
        <div class="auth-hero">
          <div class="auth-3d-bg" id="auth-3d-canvas"></div>
          <div class="auth-hero-content">
            <div class="brand-mark">
              <div class="brand-cube">SV</div>
              <span>SQL VISION</span>
            </div>
            <h1>Learn SQL Inside an Interactive 3D World.</h1>
            <p>Move beyond static textbooks. Visualize joins, B-Tree indexes, subqueries, and window functions in real-time 3D while practicing real SQL queries.</p>
          </div>
          <div class="auth-feature-grid">
            <div class="auth-feature">
              <strong>20 Interactive 3D Topics</strong>
              <span>From SELECT basics to Window Functions & Capstone Projects.</span>
            </div>
            <div class="auth-feature">
              <strong>Adaptive Placement</strong>
              <span>15-question initial quiz recommends your ideal starting level.</span>
            </div>
            <div class="auth-feature">
              <strong>Topic Assessments</strong>
              <span>5-question mastery gates (3/5 to unlock) with instant explanations.</span>
            </div>
            <div class="auth-feature">
              <strong>Streaks & Analytics</strong>
              <span>Daily habit calendar, live SQL sandbox, and Chart.js progress tracking.</span>
            </div>
          </div>
        </div>

        <div class="auth-panel">
          <div class="auth-card">
            <div class="auth-tabs">
              <button class="auth-tab ${isLogin ? "active" : ""}" id="tab-login" type="button">Sign In</button>
              <button class="auth-tab ${!isLogin ? "active" : ""}" id="tab-register" type="button">Create Account</button>
            </div>

            <h2>${isLogin ? "Welcome back" : "Start your SQL journey"}</h2>
            <p class="subtitle">${isLogin ? "Sign in to resume your personalized 3D learning path." : "Create your student account to track progress, streaks, and scores."}</p>

            <div id="auth-error"></div>

            ${isLogin ? `
              <form id="auth-form">
                <div class="form-group">
                  <label for="login-email">Email Address</label>
                  <input class="form-input" id="login-email" type="email" placeholder="student@example.com" required autocomplete="email" />
                </div>
                <div class="form-group">
                  <label for="login-password">Password</label>
                  <input class="form-input" id="login-password" type="password" placeholder="Enter your password" required autocomplete="current-password" />
                </div>
                <button class="btn btn-primary btn-block" type="submit" id="auth-submit">Sign In to SQL VISION</button>
              </form>
              <p style="text-align:center;margin-top:18px;font-size:13px;color:var(--text-dim);">
                New here? <a href="#" id="switch-to-reg">Create a free student account</a>
              </p>
            ` : `
              <form id="auth-form">
                <div class="form-group">
                  <label for="reg-name">Full Name</label>
                  <input class="form-input" id="reg-name" type="text" placeholder="Aarav Sharma" required minlength="2" />
                </div>
                <div class="form-group">
                  <label for="reg-email">Email Address</label>
                  <input class="form-input" id="reg-email" type="email" placeholder="student@example.com" required autocomplete="email" />
                </div>
                <div class="form-group">
                  <label for="reg-password">Password</label>
                  <input class="form-input" id="reg-password" type="password" placeholder="At least 6 characters" required minlength="6" autocomplete="new-password" />
                </div>
                <div class="form-group">
                  <label for="reg-confirm">Confirm Password</label>
                  <input class="form-input" id="reg-confirm" type="password" placeholder="Re-enter your password" required minlength="6" autocomplete="new-password" />
                </div>
                <button class="btn btn-primary btn-block" type="submit" id="auth-submit">Create Account & Start</button>
              </form>
              <p style="text-align:center;margin-top:18px;font-size:13px;color:var(--text-dim);">
                Already have an account? <a href="#" id="switch-to-login">Sign in</a>
              </p>
            `}
          </div>
        </div>
      </div>
    `;

    // Start ambient 3D hero scene
    const canvasHost = document.getElementById("auth-3d-canvas");
    if (canvasHost && window.SQLVision3D) {
      const mgr = new window.SQLVision3D.SceneManager(canvasHost, {
        transparentBg: true,
        noGrid: true,
        disableControls: true,
      });
      mgr.load("auth_hero");
      State.activeSceneMgr = mgr;
    }

    document.getElementById("tab-login").onclick = () => renderAuthView("login");
    document.getElementById("tab-register").onclick = () => renderAuthView("register");
    const swReg = document.getElementById("switch-to-reg");
    if (swReg) swReg.onclick = (e) => { e.preventDefault(); renderAuthView("register"); };
    const swLogin = document.getElementById("switch-to-login");
    if (swLogin) swLogin.onclick = (e) => { e.preventDefault(); renderAuthView("login"); };

    document.getElementById("auth-form").onsubmit = async (e) => {
      e.preventDefault();
      const errBox = document.getElementById("auth-error");
      const btn = document.getElementById("auth-submit");
      errBox.innerHTML = "";
      btn.disabled = true;

      try {
        let data;
        if (isLogin) {
          data = await window.API.login({
            email: document.getElementById("login-email").value.trim(),
            password: document.getElementById("login-password").value,
          });
        } else {
          const password = document.getElementById("reg-password").value;
          const confirm = document.getElementById("reg-confirm").value;
          if (password !== confirm) {
            throw new Error("Passwords do not match.");
          }
          data = await window.API.register({
            name: document.getElementById("reg-name").value.trim(),
            email: document.getElementById("reg-email").value.trim(),
            password,
            confirm_password: confirm,
          });
        }
        window.API.setToken(data.token);
        State.user = data.user;
        toast(isLogin ? `Welcome back, ${data.user.name}!` : "Account created! Let's check your SQL level.", "success");
        window.App.routeAfterAuth();
      } catch (err) {
        errBox.innerHTML = `<div class="form-error">${window.AppState.escapeHtml(err.message)}</div>`;
      } finally {
        btn.disabled = false;
      }
    };
  }

  window.AuthView = { renderAuthView };
})();
