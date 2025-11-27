from flask import Flask, render_template
import requests

app = Flask(__name__)

BASE = "https://my-json-server.typicode.com/<jouw-gebruikersnaam>/<jouw-repo>"

@app.route("/")
def index():
    instruments = requests.get(f"{BASE}/instruments").json()
    types = requests.get(f"{BASE}/types").json()
    type_lookup = {t["id"]: t["name"] for t in types}

    return render_template("index.html", instruments=instruments, types=type_lookup)

@app.route("/instrument/<int:item_id>")
def instrument_detail(item_id):
    item = requests.get(f"{BASE}/instruments/{item_id}").json()
    types = requests.get(f"{BASE}/types").json()
    type_lookup = {t["id"]: t["name"] for t in types}

    return render_template("detail.html", item=item, types=type_lookup)

if __name__ == "__main__":
    app.run(debug=True)
