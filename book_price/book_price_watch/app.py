from flask import Flask, render_template_string, redirect
import json, csv, os
import threading
import main as bpw  # tumhara main code

app = Flask(__name__)

HTML = """
<html>
<head><title>BookPrice Watch</title>
<style>
body{font-family:Arial; background:#f2f2f2; padding:20px}
.box{background:white; padding:20px; border-radius:10px; max-width:700px; margin:auto}
.alert{background:#ffdddd; border:2px solid red; padding:15px; border-radius:10px; font-weight:bold}
.ok{background:#ddffdd; border:2px solid green; padding:15px; border-radius:10px}
table{width:100%; border-collapse:collapse; margin-top:15px}
th,td{border:1px solid #ccc; padding:8px; text-align:center}
th{background:#333; color:white}
.btn{display:inline-block; padding:12px 20px; margin:5px; border-radius:8px; text-decoration:none; color:white; font-weight:bold}
.btn1{background:#007bff}
.btn2{background:#28a745}
h1{text-align:center}
</style>
</head>
<body>
<div class="box">
<h1>📚 BookPrice Watch</h1>
<h2>{{ title }}</h2>
<p><b>Current Price:</b> {{ currency }}{{ price }}</p>
<p><b>Target Price:</b> {{ currency }}{{ target }}</p>
<p><b>Stock:</b> {{ stock }}</p>
<p><b>Discount:</b> {{ discount }}%</p>

{% if is_alert %}
<div class="alert">🔔 PRICE DROP ALERT! Price is BELOW Target! You Save {{ discount }}% OFF!</div>
{% else %}
<div class="ok">✅ No Alert - Price is still ABOVE Target</div>
{% endif %}

<br>
<!-- YAHI TUMHARE 2 OPTION HAI -->
<a class="btn btn1" href="/check">1️⃣ Manual Check</a>
<a class="btn btn2" href="/scheduler">2️⃣ Start Auto Scheduler</a>
<p><b>Scheduler Status:</b> {{ status }}</p>

<h3>Price History</h3>
<table>
<tr><th>Date</th><th>Price</th><th>Stock</th><th>Discount %</th></tr>
{% for r in rows %}
<tr><td>{{ r[0] }}</td><td>{{ r[2] }}</td><td>{{ r[5] }}</td><td>{{ r[6] }}</td></tr>
{% endfor %}
</table>
</div>
</body>
</html>
"""

scheduler_on = False

def get_data():
    with open("config.json") as f:
        config = json.load(f)
    rows = []
    if os.path.exists(config["csv_file"]):
        with open(config["csv_file"], encoding="utf-8") as f:
            reader = list(csv.reader(f))
            rows = reader[1:][-10:]
    if rows:
        last = rows[-1]
        price, stock, discount, title, currency = float(last[2]), last[5], last[6], last[1], last[3]
    else:
        price, stock, discount, title, currency = 0, "Unknown", 0, config["book_title"], config["currency"]
    target = float(config["target_price"])
    is_alert = price < target and price != 0
    status = "🟢 ON - Daily Check Chal Raha Hai" if scheduler_on else "🔴 OFF"
    return config, rows, price, stock, discount, title, currency, target, is_alert, status

@app.route("/")
def home():
    config, rows, price, stock, discount, title, currency, target, is_alert, status = get_data()
    return render_template_string(HTML, title=title, price=price, target=target, stock=stock, discount=discount, currency=currency, rows=rows, is_alert=is_alert, status=status)

# OPTION 1 - Manual Check
@app.route("/check")
def check():
    bpw.check_price()
    return redirect("/")

# OPTION 2 - Auto Scheduler
@app.route("/scheduler")
def scheduler():
    global scheduler_on
    if not scheduler_on:
        scheduler_on = True
        # Background me chalega, browser band nahi hoga
        t = threading.Thread(target=bpw.start_scheduler, daemon=True)
        t.start()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)