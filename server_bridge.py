import os, json
from flask import Flask, request, jsonify

app = Flask(__name__)
OWNER_SECRET = os.environ.get("OWNER_SECRET", "beast_master_key_777")

@app.route("/")
def health():
    return jsonify({"server": "THE BEAST Custom ARK Node", "status": "ONLINE"})

@app.route("/push_config", methods=["POST"])
def push_config():
    if request.headers.get("X-Owner-Key") != OWNER_SECRET:
        return jsonify({"error": "Unauthorized"}), 401
    payload = request.json
    with open("active_server_state.json", "w") as f:
        json.dump(payload, f, indent=2)
    rates = payload.get("rates", {})
    ini_data = f"""[/Script/ShooterGame.ShooterGameUserSettings]
XPMultiplier={rates.get('xp', 5.0)}
HarvestAmountMultiplier={rates.get('harvest', 5.0)}
TamingSpeedMultiplier={rates.get('taming', 10.0)}
BabyMatureSpeedMultiplier={rates.get('breeding', 15.0)}
"""
    with open("GameUserSettings.ini", "w") as f:
        f.write(ini_data)
    with open("god_console_roles.json", "w") as f:
        json.dump(payload.get("god_console_roles", []), f, indent=2)
    return jsonify({"ok": True, "applied_action": payload.get("action", "CONFIG_UPDATE")})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8090)))
