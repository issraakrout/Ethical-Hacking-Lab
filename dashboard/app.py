from flask import Flask, render_template_string
import json, re
from datetime import datetime

app = Flask(__name__)

def parse_suricata_logs():
    alerts = []
    try:
        with open('/var/log/suricata/fast.log', 'r') as f:
            for line in f.readlines()[-500:]:
                match = re.match(
                    r'(\S+)\s+\[\*\*\]\s+\[[\d:]+\]\s+(.+?)\s+\[\*\*\].*\{(\w+)\}\s+(\S+)\s+->\s+(\S+)',
                    line)
                if match:
                    alerts.append({
                        'time': match.group(1),
                        'alert': match.group(2),
                        'proto': match.group(3),
                        'src': match.group(4),
                        'dst': match.group(5)
                    })
    except:
        pass
    return alerts

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Mini SIEM Dashboard</title>
    <meta http-equiv="refresh" content="5">
    <style>
        body { background:#0a0a0a; color:#00ff41; font-family:monospace; padding:20px; }
        h1 { color:#00ff41; border-bottom:1px solid #00ff41; padding-bottom:10px; }
        .stats { display:flex; gap:20px; margin:20px 0; }
        .stat-box { background:#111; border:1px solid #00ff41; padding:15px 25px; border-radius:5px; }
        .stat-box h2 { margin:0; font-size:2em; color:#ff0040; }
        .stat-box p { margin:5px 0 0; font-size:0.8em; }
        table { width:100%; border-collapse:collapse; margin-top:20px; }
        th { background:#00ff41; color:#000; padding:10px; text-align:left; }
        td { padding:8px 10px; border-bottom:1px solid #1a1a1a; font-size:0.85em; }
        tr:hover { background:#111; }
        .high { color:#ff0040; }
        .med { color:#ffaa00; }
        .badge { padding:2px 8px; border-radius:3px; font-size:0.75em; }
    </style>
</head>
<body>
    <h1>🛡️ Mini SIEM Dashboard — Ethical Hacking Lab</h1>
    <div class="stats">
        <div class="stat-box">
            <h2>{{ alerts|length }}</h2>
            <p>Total Alerts</p>
        </div>
        <div class="stat-box">
            <h2 style="color:#ffaa00">LIVE</h2>
            <p>Suricata IDS Status</p>
        </div>
        <div class="stat-box">
            <h2>10.0.1.7</h2>
            <p>Attacker IP (Kali)</p>
        </div>
        <div class="stat-box">
            <h2>10.0.1.8</h2>
            <p>Target IP (Met3)</p>
        </div>
    </div>
    <table>
        <tr>
            <th>Timestamp</th>
            <th>Alert</th>
            <th>Protocol</th>
            <th>Source</th>
            <th>Destination</th>
        </tr>
        {% for a in alerts|reverse %}
        <tr>
            <td>{{ a.time }}</td>
            <td class="high">{{ a.alert }}</td>
            <td>{{ a.proto }}</td>
            <td class="med">{{ a.src }}</td>
            <td>{{ a.dst }}</td>
        </tr>
        {% endfor %}
    </table>
    <p style="margin-top:20px;color:#444">Auto-refreshes every 5 seconds</p>
</body>
</html>
'''

@app.route('/')
def index():
    alerts = parse_suricata_logs()
    return render_template_string(HTML, alerts=alerts)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
