from flask import Flask

app = Flask(__name__)

@app.route("/api/status")
def status():
    return {
        "status": "active",
        "uptime": "24h",
        "version": 1.0
    }

if __name__ == "__main__":
    app.run(debug=True)