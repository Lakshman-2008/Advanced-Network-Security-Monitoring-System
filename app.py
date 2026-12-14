


from flask import Flask, render_template, jsonify
import psutil
import time
from datetime import datetime

app = Flask(__name__)

start_time = time.time()

security_events = [
    {
        "type": "Suspicious Connection",
        "severity": "High",
        "source": "192.168.1.105",
        "status": "Detected"
    },
    {
        "type": "Unusual Traffic",
        "severity": "Medium",
        "source": "192.168.1.110",
        "status": "Monitoring"
    },
    {
        "type": "Unknown Protocol",
        "severity": "Low",
        "source": "192.168.1.115",
        "status": "Reviewed"
    }
]


def get_network_data():

    net = psutil.net_io_counters()

    try:
        connections = psutil.net_connections(kind="inet")
        active_connections = sum(
            1 for c in connections if c.status == "ESTABLISHED"
        )
    except (psutil.AccessDenied, OSError):
        active_connections = 0

    return {
        "bytes_sent": round(net.bytes_sent / (1024 * 1024), 2),
        "bytes_recv": round(net.bytes_recv / (1024 * 1024), 2),
        "packets_sent": net.packets_sent,
        "packets_received": net.packets_recv,
        "active_connections": active_connections
    }


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/network")
def network_api():
    return jsonify({
        "network": get_network_data(),
        "events": security_events,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    })


@app.route("/api/stats")
def stats_api():
    data = get_network_data()

    return jsonify({
        "total_sent": data["bytes_sent"],
        "total_received": data["bytes_recv"],
        "active_connections": data["active_connections"],
        "total_alerts": len(security_events),
        "system_uptime": round((time.time() - start_time) / 60, 2)
    })


@app.route("/api/events")
def events_api():
    return jsonify(security_events)


@app.route("/health")
def health():
    return jsonify({
        "status": "Online",
        "application": "Advanced Network Security Monitoring System",
        "theme": "Cyber Neon Royal Blue",
        "dashboard": "Centre White"
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
