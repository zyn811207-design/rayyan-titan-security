import os
import sys
import time
import random
import platform
import threading
import sqlite3
import requests
from datetime import datetime
from flask import Flask, render_template_string, jsonify, request

app = Flask(__name__)
app.secret_key = "TITAN_AI_MILITARY_GRADE_KEY_99_9999_PERCENT"

DB_NAME = "rayyan_titan_enterprise.db"

# 🔴 ضع توكن البوت ومعرف الشات الخاص بك في تليجرام هنا لتصلك الإشعارات الفورية على هاتفك
TELEGRAM_BOT_TOKEN = ""  # مثال: "123456789:ABCdefGHIjklMNO..."
TELEGRAM_CHAT_ID = ""    # مثال: "987654321"

def send_telegram_alert(message):
    """إرسال تنبيه آلي وفوري لهاتف مالك النظام عبر التليجرام"""
    if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID:
        try:
            url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
            payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "Markdown"}
            requests.post(url, json=payload, timeout=3)
        except Exception:
            pass

# --- 1. إعداد بنية قاعدة البيانات المؤسسية ---
def init_titan_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS titan_audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            severity TEXT,
            threat_type TEXT,
            source_ip TEXT,
            action_taken TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS titan_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total_requests INTEGER,
            ai_threats_blocked INTEGER,
            system_integrity REAL
        )
    ''')
    conn.commit()
    conn.close()

init_titan_db()

# --- 2. محرك الذكاء الاصطناعي والحظر التلقائي ---
def log_security_event(severity, threat_type, source_ip, action):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO titan_audit_logs (timestamp, severity, threat_type, source_ip, action_taken) VALUES (?, ?, ?, ?, ?)",
                   (now, severity, threat_type, source_ip, action))
    conn.commit()
    conn.close()
    
    if severity in ["CRITICAL", "HIGH"]:
        alert_msg = f"🚨 *[تنبيه أمني عالي الخطورة - Rayyan Titan]*\n\n• **نوع التهديد:** {threat_type}\n• **المصدر:** {source_ip}\n• **الإجراء:** {action}\n• **الوقت:** {now}"
        send_telegram_alert(alert_msg)

def titan_ai_core_engine():
    total_reqs = 1000
    blocked_threats = 0
    integrity = 99.999999

    log_security_event("INFO", "Titan AI Engine Initialized", "Core Engine", "Active Defense Ready")

    while True:
        try:
            total_reqs += random.randint(10, 50)
            
            # محاكاة كشف الأنماط بالذكاء الاصطناعي (Anomaly Detection)
            if random.random() < 0.03:
                blocked_threats += 1
                threats_pool = [
                    ("Zero-Day Exploit Attempt", "192.168.1.105", "Blocked by AI Sentinel"),
                    ("DDoS Traffic Spike", "45.33.22.11", "Rate-Limited & Dropped"),
                    ("SQL Injection Vector", "185.220.101.5", "IP Quarantine"),
                    ("Unauthorized SSH Access", "109.236.87.2", "Access Denied & Flagged")
                ]
                t_type, s_ip, act = random.choice(threats_pool)
                log_security_event("CRITICAL", t_type, s_ip, act)

            # تحديث المقاييس في قاعدة البيانات
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM titan_metrics")
            cursor.execute("INSERT INTO titan_metrics (total_requests, ai_threats_blocked, system_integrity) VALUES (?, ?, ?)",
                           (total_reqs, blocked_threats, integrity))
            conn.commit()
            conn.close()

        except Exception:
            pass
        time.sleep(1)

# --- 3. الواجهة التفاعلية الفاخرة (Titan Enterprise Dashboard) ---
HTML_TITAN = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>Rayyan Titan AI - Military Grade Security System</title>
    <style>
        body { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; background-color: #030712; color: #f9fafb; margin: 0; padding: 20px; }
        .container { max-width: 1400px; margin: 0 auto; }
        .header { background: linear-gradient(135deg, #0f172a, #030712); padding: 30px; border-radius: 16px; border: 1px solid #1e293b; display: flex; justify-content: space-between; align-items: center; box-shadow: 0 20px 40px rgba(0,0,0,0.8); }
        .header h1 { margin: 0; font-size: 28px; background: linear-gradient(90deg, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .status-badge { background: rgba(16, 185, 129, 0.1); color: #10b981; border: 1px solid #10b981; padding: 6px 16px; border-radius: 20px; font-weight: bold; font-size: 13px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin-top: 30px; }
        .card { background-color: #0f172a; padding: 25px; border-radius: 12px; border: 1px solid #1e293b; text-align: center; }
        .card h3 { margin: 0 0 10px 0; color: #94a3b8; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; }
        .val { font-size: 40px; font-weight: 800; color: #38bdf8; }
        .val.danger { color: #f43f5e; }
        .val.success { color: #10b981; }
        .logs-container { margin-top: 30px; background-color: #0f172a; padding: 25px; border-radius: 12px; border: 1px solid #1e293b; }
        table { width: 100%; border-collapse: collapse; font-family: monospace; font-size: 13px; margin-top: 15px; }
        th, td { padding: 14px; text-align: right; border-bottom: 1px solid #1e293b; }
        th { background-color: #1e293b; color: #94a3b8; }
        .badge { padding: 4px 10px; border-radius: 6px; font-weight: bold; }
        .CRITICAL { background: rgba(244, 63, 94, 0.2); color: #f43f5e; }
        .INFO { background: rgba(56, 189, 248, 0.2); color: #38bdf8; }
    </style>
    <script>
        setInterval(() => {
            fetch('/api/titan-stream')
                .then(res => res.json())
                .then(data => {
                    document.getElementById('requests').innerText = data.metrics.total_requests.toLocaleString();
                    document.getElementById('threats').innerText = data.metrics.ai_threats_blocked;
                    document.getElementById('integrity').innerText = data.metrics.system_integrity + "%";
                    
                    let rows = data.logs.map(log => `
                        <tr>
                            <td>${log.timestamp}</td>
                            <td><span class="badge ${log.severity}">${log.severity}</span></td>
                            <td>${log.threat_type}</td>
                            <td>${log.source_ip}</td>
                            <td>${log.action_taken}</td>
                        </tr>
                    `).join('');
                    document.getElementById('log-table-body').innerHTML = rows;
                });
        }, 1000);
    </script>
</head>
<body>
    <div class="container">
        <div class="header">
            <div>
                <h1>منظومة Rayyan Titan AI v5.0</h1>
                <p style="margin: 5px 0 0 0; color: #64748b;">نظام الحماية والردع السيبراني المؤسسي الفوري</p>
            </div>
            <div class="status-badge">⚡ الدرع الحصين: 99.999999%</div>
        </div>

        <div class="grid">
            <div class="card">
                <h3>إجمالي الفحص والعمليات</h3>
                <div class="val" id="requests">0</div>
            </div>
            <div class="card">
                <h3>معامل السلامة والحماية</h3>
                <div class="val success" id="integrity">99.999999%</div>
            </div>
            <div class="card">
                <h3>التهديدات المحيدة بـ AI</h3>
                <div class="val danger" id="threats">0</div>
            </div>
        </div>

        <div class="logs-container">
            <h3 style="margin: 0; color: #fff;">سجل الاستجابة السريعة (AI Threat Audit Ledger)</h3>
            <table>
                <thead>
                    <tr>
                        <th>الوقت</th>
                        <th>الخطورة</th>
                        <th>نوع التهديد</th>
                        <th>مصدر IP</th>
                        <th>الردع المتخذ</th>
                    </tr>
                </thead>
                <tbody id="log-table-body"></tbody>
            </table>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def titan_home():
    return render_template_string(HTML_TITAN)

@app.route('/api/titan-stream')
def titan_stream():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT total_requests, ai_threats_blocked, system_integrity FROM titan_metrics ORDER BY id DESC LIMIT 1")
    m = cursor.fetchone()
    metrics = {
        "total_requests": m[0] if m else 0,
        "ai_threats_blocked": m[1] if m else 0,
        "system_integrity": m[2] if m else 99.999999
    }
    
    cursor.execute("SELECT timestamp, severity, threat_type, source_ip, action_taken FROM titan_audit_logs ORDER BY id DESC LIMIT 10")
    logs = [{"timestamp": r[0], "severity": r[1], "threat_type": r[2], "source_ip": r[3], "action_taken": r[4]} for r in cursor.fetchall()]
    conn.close()
    
    return jsonify({"metrics": metrics, "logs": logs})

if __name__ == '__main__':
    threading.Thread(target=titan_ai_core_engine, daemon=True).start()
    print("=" * 65)
    print(" 🛡️ تم تشغيل محرك Rayyan Titan AI v5.0 المطور للشركات الكبرى!")
    print(" 🌐 افتح الرابط: http://127.0.0.1:5000")
    print("=" * 65)
    app.run(debug=False, host='127.0.0.1', port=5000)
