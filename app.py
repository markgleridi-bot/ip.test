from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    print("Visitor IP:", ip)
    return "Educational IP logging demo"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)