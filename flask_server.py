from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/setfromgestures/<cmd>")
def receive_cmd(cmd):
    if cmd not in ["100", "010", "001"]:
        return jsonify({"status": "invalid command"}), 400

    print("📥 CMD received:", cmd)
    return jsonify({"status": "ok", "cmd": cmd})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
