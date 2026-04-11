from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from monitor.anomaly_detector import detect_anomalies
from llm.explainer import explain_anomaly

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
<html>
<head>
    <title>Pipeline Monitor</title>
    <link href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg: #f7f5f0;
            --surface: #ffffff;
            --ink: #0d0d0d;
            --ink-soft: #5a5a5a;
            --red: #e63329;
            --red-soft: #fdf1f0;
            --yellow: #f5c842;
            --green: #1db36b;
            --border: #e0ddd6;
            --mono: 'Space Mono', monospace;
            --sans: 'Syne', sans-serif;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: var(--sans);
            background: var(--bg);
            color: var(--ink);
            min-height: 100vh;
        }

        /* ── HEADER ── */
        header {
            background: var(--ink);
            padding: 0 48px;
            height: 72px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .logo-text {
            font-size: 18px;
            font-weight: 800;
            color: white;
            letter-spacing: -0.3px;
        }

        .logo-text span {
            color: var(--red);
        }

        .header-right {
            display: flex;
            align-items: center;
            gap: 24px;
        }

        .live-indicator {
            display: flex;
            align-items: center;
            gap: 8px;
            font-family: var(--mono);
            font-size: 11px;
            color: var(--green);
            letter-spacing: 1px;
        }

        .live-dot {
            width: 8px;
            height: 8px;
            background: var(--green);
            border-radius: 50%;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.5; transform: scale(0.8); }
        }

        .header-time {
            font-family: var(--mono);
            font-size: 11px;
            color: #666;
        }

        /* ── HERO STRIP ── */
        .hero {
            background: var(--ink);
            padding: 48px 48px 56px;
            border-bottom: 3px solid var(--red);
        }

        .hero-label {
            font-family: var(--mono);
            font-size: 10px;
            letter-spacing: 3px;
            color: #666;
            margin-bottom: 12px;
            text-transform: uppercase;
        }

        .hero-title {
            font-size: 52px;
            font-weight: 800;
            color: white;
            line-height: 1;
            letter-spacing: -2px;
            margin-bottom: 16px;
        }

        .hero-title span {
            color: var(--red);
        }

        .hero-sub {
            font-family: var(--mono);
            font-size: 12px;
            color: #888;
            max-width: 480px;
            line-height: 1.7;
        }

        /* ── STATS BAR ── */
        .stats-bar {
            background: white;
            border-bottom: 1px solid var(--border);
            padding: 0 48px;
            display: flex;
            gap: 0;
        }

        .stat {
            padding: 20px 40px 20px 0;
            margin-right: 40px;
            border-right: 1px solid var(--border);
        }

        .stat:last-child {
            border-right: none;
        }

        .stat-value {
            font-size: 28px;
            font-weight: 800;
            letter-spacing: -1px;
            line-height: 1;
            margin-bottom: 4px;
        }

        .stat-label {
            font-family: var(--mono);
            font-size: 10px;
            letter-spacing: 1.5px;
            color: var(--ink-soft);
            text-transform: uppercase;
        }

        .stat-value.red { color: var(--red); }
        .stat-value.green { color: var(--green); }

        /* ── MAIN ── */
        main {
            max-width: 1100px;
            margin: 48px auto;
            padding: 0 48px;
        }

        .section-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 24px;
        }

        .section-title {
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 2px;
            text-transform: uppercase;
            color: var(--ink-soft);
            font-family: var(--mono);
        }

        .scan-btn {
            background: var(--red);
            color: white;
            border: none;
            padding: 12px 28px;
            font-family: var(--sans);
            font-size: 14px;
            font-weight: 700;
            border-radius: 6px;
            cursor: pointer;
            letter-spacing: 0.3px;
            transition: all 0.15s;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .scan-btn:hover {
            background: #c4251c;
            transform: translateY(-1px);
            box-shadow: 0 4px 16px rgba(230, 51, 41, 0.3);
        }

        .scan-btn:active { transform: translateY(0); }

        .scan-btn svg {
            width: 16px;
            height: 16px;
        }

        /* ── ANOMALY CARDS ── */
        .anomaly-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 12px;
            margin-bottom: 16px;
            overflow: hidden;
            transition: box-shadow 0.2s;
            animation: slideIn 0.3s ease forwards;
            opacity: 0;
            transform: translateY(8px);
        }

        @keyframes slideIn {
            to { opacity: 1; transform: translateY(0); }
        }

        .anomaly-card:hover {
            box-shadow: 0 4px 24px rgba(0,0,0,0.08);
        }

        .card-header {
            padding: 20px 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            border-bottom: 1px solid var(--border);
        }

        .card-header-left {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .anomaly-badge {
            background: var(--red-soft);
            color: var(--red);
            padding: 4px 10px;
            border-radius: 4px;
            font-family: var(--mono);
            font-size: 10px;
            font-weight: 700;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            border: 1px solid #f5c5c2;
        }

        .anomaly-badge.warning {
            background: #fffbeb;
            color: #b45309;
            border-color: #fde68a;
        }

        .card-timestamp {
            font-family: var(--mono);
            font-size: 11px;
            color: #aaa;
        }

        .card-body {
            padding: 20px 24px;
        }

        /* ── SPIKE TABLE ── */
        .spike-table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 16px;
            font-size: 13px;
        }

        .spike-table th {
            text-align: left;
            font-family: var(--mono);
            font-size: 10px;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            color: var(--ink-soft);
            padding: 8px 12px;
            background: var(--bg);
            border-bottom: 1px solid var(--border);
        }

        .spike-table td {
            padding: 10px 12px;
            border-bottom: 1px solid #f0ede8;
            font-family: var(--mono);
            font-size: 12px;
        }

        .spike-table tr:last-child td { border-bottom: none; }

        .spike-value {
            color: var(--red);
            font-weight: 700;
        }

        .spike-bar-cell { width: 200px; }

        .spike-bar-bg {
            background: var(--bg);
            border-radius: 2px;
            height: 6px;
            overflow: hidden;
        }

        .spike-bar-fill {
            background: var(--red);
            height: 100%;
            border-radius: 2px;
            transition: width 0.6s ease;
        }

        /* ── EXPLAIN BTN ── */
        .explain-btn {
            background: transparent;
            color: var(--ink);
            border: 1.5px solid var(--border);
            padding: 9px 20px;
            font-family: var(--sans);
            font-size: 13px;
            font-weight: 600;
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.15s;
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .explain-btn:hover {
            border-color: var(--ink);
            background: var(--ink);
            color: white;
        }

        /* ── EXPLANATION ── */
        .explanation-box {
            margin-top: 16px;
            padding: 20px 24px;
            background: #fafaf8;
            border-radius: 8px;
            border: 1px solid var(--border);
            border-left: 3px solid var(--ink);
            display: none;
            animation: fadeIn 0.3s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(4px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .explanation-label {
            font-family: var(--mono);
            font-size: 10px;
            letter-spacing: 2px;
            text-transform: uppercase;
            color: var(--ink-soft);
            margin-bottom: 10px;
        }

        .explanation-text {
            font-size: 14px;
            line-height: 1.75;
            color: #333;
        }

        /* ── EMPTY / LOADING STATES ── */
        .empty-state {
            text-align: center;
            padding: 80px 40px;
            color: var(--ink-soft);
        }

        .empty-icon {
            font-size: 48px;
            margin-bottom: 16px;
            display: block;
        }

        .empty-title {
            font-size: 18px;
            font-weight: 700;
            margin-bottom: 8px;
        }

        .empty-sub {
            font-family: var(--mono);
            font-size: 12px;
            color: #aaa;
        }

        .loading-bar {
            height: 2px;
            background: var(--border);
            border-radius: 2px;
            overflow: hidden;
            margin-bottom: 32px;
        }

        .loading-fill {
            height: 100%;
            background: var(--red);
            border-radius: 2px;
            animation: loading 1.5s ease infinite;
        }

        @keyframes loading {
            0% { width: 0%; margin-left: 0; }
            50% { width: 60%; margin-left: 20%; }
            100% { width: 0%; margin-left: 100%; }
        }
    </style>

    <script>
        // update clock
        function updateClock() {
            const el = document.getElementById("clock");
            if (el) el.textContent = new Date().toLocaleTimeString();
        }
        setInterval(updateClock, 1000);

        function parseSpikeData(detail) {
            const matches = [...detail.matchAll(/(\d{4}-\d{2}-\d{2}|\d{4},\s*\d{1,2},\s*\d{1,2}).*?:\s*([\d.]+)/g)];
            if (matches.length === 0) {
                // try datetime.date format
                const altMatches = [...detail.matchAll(/datetime\.date\((\d+),\s*(\d+),\s*(\d+)\):\s*([\d.]+)/g)];
                return altMatches.map(m => ({
                    date: `${m[1]}-${String(m[2]).padStart(2,'0')}-${String(m[3]).padStart(2,'0')}`,
                    value: parseFloat(m[4])
                }));
            }
            return matches.map(m => ({ date: m[1], value: parseFloat(m[2]) }));
        }

        function buildSpikeTable(spikes) {
            if (!spikes.length) return '';
            const max = Math.max(...spikes.map(s => s.value));
            const rows = spikes.map(s => `
                <tr>
                    <td>${s.date}</td>
                    <td class="spike-value">$${s.value.toLocaleString()}</td>
                    <td class="spike-bar-cell">
                        <div class="spike-bar-bg">
                            <div class="spike-bar-fill" style="width:${(s.value/max*100).toFixed(1)}%"></div>
                        </div>
                    </td>
                </tr>
            `).join('');
            return `
                <table class="spike-table">
                    <thead><tr><th>Date</th><th>Revenue</th><th>Relative Magnitude</th></tr></thead>
                    <tbody>${rows}</tbody>
                </table>
            `;
        }

        async function fetchAnomalies() {
            const results = document.getElementById("results");
            results.innerHTML = `
                <div class="loading-bar"><div class="loading-fill"></div></div>
                <div class="empty-state">
                    <span class="empty-icon">⚙️</span>
                    <div class="empty-title">Scanning pipeline...</div>
                    <div class="empty-sub">Querying database and running detection algorithms</div>
                </div>
            `;

            const response = await fetch("/anomalies");
            const data = await response.json();

            document.getElementById("stat-anomalies").textContent = data.length;
            document.getElementById("stat-status").textContent = data.length === 0 ? "HEALTHY" : "ALERT";
            document.getElementById("stat-status").className = "stat-value " + (data.length === 0 ? "green" : "red");

            if (data.length === 0) {
                results.innerHTML = `
                    <div class="empty-state">
                        <span class="empty-icon">✅</span>
                        <div class="empty-title">All clear</div>
                        <div class="empty-sub">No anomalies detected in the pipeline</div>
                    </div>
                `;
                return;
            }

            results.innerHTML = "";
            const now = new Date().toLocaleTimeString();

            data.forEach((anomaly, index) => {
                const spikes = parseSpikeData(anomaly.detail);
                const tableHTML = anomaly.type === 'spike' && spikes.length > 0
                    ? buildSpikeTable(spikes)
                    : `<p style="font-size:14px;color:#555;margin-bottom:16px;">${anomaly.detail}</p>`;

                const card = document.createElement('div');
                card.className = 'anomaly-card';
                card.style.animationDelay = `${index * 0.08}s`;
                card.innerHTML = `
                    <div class="card-header">
                        <div class="card-header-left">
                            <span class="anomaly-badge">${anomaly.type}</span>
                        </div>
                        <span class="card-timestamp">Detected at ${now}</span>
                    </div>
                    <div class="card-body">
                        ${tableHTML}
                        <button class="explain-btn" onclick="explainAnomaly(${index}, this)">
                            <span>✦</span> Explain with AI
                        </button>
                        <div class="explanation-box" id="explanation-${index}">
                            <div class="explanation-label">✦ LLM Analysis</div>
                            <div class="explanation-text" id="explanation-text-${index}"></div>
                        </div>
                    </div>
                `;
                results.appendChild(card);
            });
        }

        async function explainAnomaly(index, btn) {
            const box = document.getElementById(`explanation-${index}`);
            const textEl = document.getElementById(`explanation-text-${index}`);
            box.style.display = "block";
            textEl.textContent = "Analyzing anomaly...";
            btn.disabled = true;
            btn.textContent = "⏳ Thinking...";

            const response = await fetch(`/explain/${index}`);
            const explanation = await response.json();

            textEl.textContent = explanation;
            btn.textContent = "✦ Explained";
            btn.style.opacity = "0.5";
        }
    </script>
</head>
<body onload="updateClock()">

    <header>
        <div class="logo">
            <div class="logo-text">Pipeline<span>Monitor</span></div>
        </div>
        <div class="header-right">
            <div class="live-indicator">
                <div class="live-dot"></div>
                LIVE
            </div>
            <div class="header-time" id="clock">--:--:--</div>
        </div>
    </header>

    <div class="hero">
        <div class="hero-label">// DATA PIPELINE INTELLIGENCE</div>
        <div class="hero-title">Anomaly<br><span>Detection</span></div>
        <div class="hero-sub">Real-time monitoring of your data pipelines with LLM-powered root cause analysis.</div>
    </div>

    <div class="stats-bar">
        <div class="stat">
            <div class="stat-value" id="stat-anomalies">—</div>
            <div class="stat-label">Anomalies Found</div>
        </div>
        <div class="stat">
            <div class="stat-value green" id="stat-status">IDLE</div>
            <div class="stat-label">Pipeline Status</div>
        </div>
        <div class="stat">
            <div class="stat-value">Groq</div>
            <div class="stat-label">LLM Provider</div>
        </div>
        <div class="stat">
            <div class="stat-value">Llama 3.3</div>
            <div class="stat-label">Model</div>
        </div>
    </div>

    <main>
        <div class="section-header">
            <span class="section-title">// Pipeline Scan</span>
            <button class="scan-btn" onclick="fetchAnomalies()">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/>
                </svg>
                Run Detection
            </button>
        </div>

        <div id="results">
            <div class="empty-state">
                <span class="empty-icon">📡</span>
                <div class="empty-title">Ready to scan</div>
                <div class="empty-sub">Click "Run Detection" to start anomaly analysis</div>
            </div>
        </div>
    </main>

</body>
</html>
    """
@app.get("/anomalies")
def anomalies():
    return detect_anomalies()

@app.get("/explain/{anomaly_id}")
def explain(anomaly_id: int):
    anomalies = detect_anomalies()
    return explain_anomaly(anomalies[anomaly_id])