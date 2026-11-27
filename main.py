from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
        return "Welcome! This is YOUR NAME Cloud Computing Lab 5"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)
