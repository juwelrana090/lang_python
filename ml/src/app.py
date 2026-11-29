# Flask = Python-এর Express 🚂
# node index.js → python app.py → browser-এ http://localhost:3000

from flask import Flask

# const app = express()
app = Flask(__name__)

# app.get("/", (req, res) => res.send("..."))
@app.route("/")
def home():
    return """
    <h1>Hello from Python! 🐍</h1>
    <p>Express-এর বদলে Flask চালাচ্ছে</p>
    """

# Dynamic route — Express: app.get("/user/:name", (req, res) => ...)
# URL-এর <name> টুকু function-এর parameter হয়ে যায় (req.params.name-এর মতো)
@app.route("/user/<name>")
def user(name):
    return f"<h1>Hello {name}!</h1><p>URL থেকে এসেছি</p>"

# app.listen(3000, ...)
if __name__ == "__main__":
    app.run(port=3000, debug=True)
    # debug=True → nodemon-এর মতো auto-reload (কোড বদলালে server নিজেই restart)
    # port=3000 দিলাম তোমার Express অভ্যাসের জন্য — Flask-এর default 5000
    # টিপ: 3000-এ যদি পুরনো Node app চলতে থাকে, এখানে আরেকটা port দাও
