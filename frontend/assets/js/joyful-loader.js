(function () {
  // Inject Joyful Gateway Loader HTML & Styles dynamically on DOM load
  const styleLink = document.createElement('link');
  styleLink.rel = 'stylesheet';
  styleLink.href = '/assets/css/loader.css';
  document.head.appendChild(styleLink);

  const loaderEl = document.createElement('div');
  loaderEl.id = 'joyful-app-loader';
  loaderEl.className = 'joyful-loader-backdrop';
  loaderEl.innerHTML = `
    <div class="joyful-loader-content">
      <div class="joyful-icon-wrapper">
        <div class="joyful-aura"></div>
        <img src="/assets/img/logo.png" alt="TAKEZY" style="position:relative;width:72px;height:72px;border-radius:18px;object-fit:contain;box-shadow:0 12px 28px -4px rgba(15,82,186,0.38);animation:joyfulBounce 1.6s cubic-bezier(0.28,0.84,0.42,1) infinite;">
      </div>
      <div class="joyful-title"><span>TAKEZY</span></div>
      <div class="joyful-status" id="joyful-loader-status">
        <span>Connecting to server</span>
        <span class="joyful-dots"><span></span><span></span><span></span></span>
      </div>
      <div class="joyful-retry-box" id="joyful-loader-retry">
        <span style="font-size:12px;color:#ef4444;" id="joyful-loader-err">Backend is waking up (Render free tier may take 30s)</span>
        <button class="joyful-retry-btn" onclick="window.JoyfulLoader.checkBackend()">Retry Connection</button>
      </div>
    </div>
  `;

  // Insert at top of body as early as possible
  if (document.body) {
    document.body.appendChild(loaderEl);
  } else {
    document.addEventListener('DOMContentLoaded', () => document.body.appendChild(loaderEl));
  }

  let isResolved = false;

  async function checkBackend() {
    const statusEl = document.getElementById('joyful-loader-status');
    const retryBox = document.getElementById('joyful-loader-retry');
    if (statusEl) statusEl.innerHTML = `<span>Connecting to server</span><span class="joyful-dots"><span></span><span></span><span></span></span>`;
    if (retryBox) retryBox.classList.remove('active');

    const defaultBase = (location.hostname.endsWith('vercel.app') || !['localhost','127.0.0.1'].includes(location.hostname))
      ? 'https://rentzy-backend-z3df.onrender.com'
      : '';
    const base = localStorage.getItem('API_BASE') || window.API_BASE || defaultBase;

    try {
      // Trigger backend health check or categories check
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 12000); // 12s timeout per probe
      
      const res = await fetch(`${base}/api/health`, {
        method: 'GET',
        signal: controller.signal
      });
      clearTimeout(timeoutId);

      if (res.ok || res.status === 200 || res.status === 404) {
        completeLoader();
        return;
      } else {
        throw new Error(`HTTP ${res.status}`);
      }
    } catch (err) {
      console.warn('Backend ping awaiting response...', err);
      if (!isResolved) {
        // Backend might be spinning up on Render (free tier cold start)
        if (statusEl) statusEl.innerHTML = `<span>Waking up server... please wait</span>`;
        if (retryBox) retryBox.classList.add('active');
        // Auto retry after 5 seconds
        setTimeout(() => {
          if (!isResolved) checkBackend();
        }, 5000);
      }
    }
  }

  function completeLoader() {
    if (isResolved) return;
    isResolved = true;
    const el = document.getElementById('joyful-app-loader');
    if (el) {
      el.classList.add('fade-out');
      setTimeout(() => {
        try { el.remove(); } catch (_) {}
      }, 500);
    }
    // Dispatch event so page scripts know backend is ready
    window.dispatchEvent(new CustomEvent('backend-ready'));
  }

  window.JoyfulLoader = {
    checkBackend,
    complete: completeLoader
  };

  // Start pinging when DOM is interactive
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', checkBackend);
  } else {
    checkBackend();
  }
})();
