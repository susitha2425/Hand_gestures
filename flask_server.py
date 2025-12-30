from flask import Flask, jsonify
import requests

app = Flask(__name__)

ESP_IP = "192.168.2.219"   # change later if needed

@app.route("/gesture/<cmd>")
def handle_gesture(cmd):
    if cmd not in ["100", "010", "001"]:
        return jsonify({"status": "invalid cmd"}), 400

    esp_url = f"http://{ESP_IP}/setfromgestures/{cmd}"

    try:
        r = requests.get(esp_url, timeout=2)
        return jsonify({
            "status": "sent to esp32",
            "cmd": cmd,
            "esp_response": r.text
        })
    except:
        return jsonify({
            "status": "esp32 not reachable",
            "cmd": cmd
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
