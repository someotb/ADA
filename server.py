from flask import Flask
import signal, sys

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello!"

@app.route("/lab")
def lab():
    return "2"

def signals(sig, frame):
    print("Server stopping...")
    print("Sever stopped!")
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGINT, signals)
    signal.signal(signal.SIGTERM, signals)
    app.run(host="0.0.0.0", port=8000)