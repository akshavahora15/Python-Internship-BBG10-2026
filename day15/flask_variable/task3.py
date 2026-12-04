from flask import Flask

app = Flask(__name__)

@app.route("/add/<int:num1>/<int:num2>")
def add(num1, num2):
    total = num1 + num2
    return f"{num1} + {num2} = {total}"

if __name__ == "__main__":
    app.run(debug=True)