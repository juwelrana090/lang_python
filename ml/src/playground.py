# ═══════════════════════════════════════════════════════════════
# Python Playground — Django/Flask/FastAPI কিছুই ছাড়া, খাঁটি Python দিয়ে web
#
# Node-এ যেমন Express ছাড়া built-in `http` module দিয়ে server চলে:
#     const http = require("http"); http.createServer(...)
# Python-এ তেমনি built-in `http.server` দিয়ে চলে — এই ফাইলটা সেটার প্রমাণ।
#
# চালাও:  python ml/src/playground.py
# দেখো:  browser-এ http://localhost:3000
# (কোনো pip install নেই — সব জিনিস Python-এর সাথেই আসে!)
# ═══════════════════════════════════════════════════════════════

from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from html import escape

PORT = 3000

# ---------- CSS (আলাদা string-এ রাখলাম যাতনা না লাগে — f-string-এ {} এসে যায়) ----------
CSS = """
<style>
  body { font-family: system-ui, sans-serif; max-width: 640px; margin: 40px auto;
         padding: 0 16px; background: #f6f8fa; color: #222; }
  .card { background: white; padding: 20px 24px; margin: 16px 0; border-radius: 10px;
          border: 1px solid #ddd; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
  input { width: 100%; padding: 10px; margin: 6px 0 14px; border: 1px solid #ccc;
          border-radius: 6px; box-sizing: border-box; font-size: 15px; }
  label { font-weight: 600; font-size: 14px; }
  button { padding: 10px 28px; background: #2563eb; color: white; border: 0;
           border-radius: 6px; font-size: 15px; cursor: pointer; }
  button:hover { background: #1d4ed8; }
  pre { background: #0d1117; color: #7ee787; padding: 14px; border-radius: 8px;
        overflow-x: auto; font-size: 14px; line-height: 1.6; }
</style>
"""

# ---------- ফল দেখানোর জিনিস: REPL-এর মতো (কোড → তার নিচে ফল) ----------
def repl(rows):
    lines = []
    for code, out in rows:
        lines.append(f">>> {code}")
        if out != "":
            lines.append(str(out))
    # escape() = PHP-র htmlspecialchars — ইনপুটের ভেতরে HTML থাকলে নিরাপদ রাখে
    return "<pre>" + escape("\n".join(lines)) + "</pre>"


# ---------- ১. প্রশ্ন + উত্তর ফর্মের ফল ----------
def quiz_result(data):
    # PHP-র $_POST["question"] → এখানে data["question"][0]
    question = data.get("question", [""])[0]
    answer = data.get("answer", [""])[0]

    rows = [
        (f'question = "{question}"', "← তোমার প্রশ্ন এখন Python variable!"),
        ("len(question)", len(question)),
        ("question.upper()", question.upper()),
        ("question.lower()", question.lower()),
        ('question[::-1]  # উল্টো!', question[::-1]),
        (f'answer = "{answer}"', "← উত্তরটাও variable"),
        ("len(answer)", len(answer)),
        (f'f"{question} → {answer}"  # f-string', f"{question} → {answer}"),
    ]
    return "<h4>👇 Python যা করলো — বাঁ দিকে কোড, নিচে ফল:</h4>" + repl(rows)


# ---------- ২. Array (Python list) playground ----------
def array_result(data):
    raw = data.get("numbers", [""])[0]

    # JS: raw.split(",").map(x => Number(x.trim()))
    # এই লাইনটাকে বলে "list comprehension" — পরে বিস্তারিত শিখবা
    try:
        numbers = [int(x.strip()) for x in raw.split(",") if x.strip()]
    except ValueError:  # JS-এর try...catch
        return ('<p style="color:#c0392b">⚠️ সংখ্যা ছাড়া কিছু বুঝতে পারিনি — '
                "শুধু সংখ্যা আর কমা দাও। এই ভুলটাই try/except দিয়ে ধরা হলো!</p>")

    if not numbers:
        return "<p>কিছু সংখ্যা তো দাও! 🙂</p>"

    rows = [
        (f"numbers = {numbers}", "← তোমার লেখা সংখ্যা Python list (JS-এর array)"),
        ("len(numbers)", len(numbers)),
        ("numbers[0]  # প্রথম — JS-এর মতোই", numbers[0]),
        ("numbers[-1]  # শেষ! JS-এ এটা নেই", numbers[-1]),
        ("sum(numbers)", sum(numbers)),
        ("max(numbers), min(numbers)", f"({max(numbers)}, {min(numbers)})"),
        ("sorted(numbers)", sorted(numbers)),
        ("sorted(numbers, reverse=True)", sorted(numbers, reverse=True)),
        ("numbers[1:3]  # slice — JS-এর .slice(1, 3)", numbers[1:3]),
        ("sum(numbers) / len(numbers)  # গড়", round(sum(numbers) / len(numbers), 2)),
    ]
    return "<h4>👇 Python যা করলো — বাঁ দিকে কোড, নিচে ফল:</h4>" + repl(rows)


# ---------- পুরো পেজ (PHP-র echo-এর মতোই HTML বানিয়ে পাঠানো) ----------
def page(quiz_html="", array_html=""):
    return f"""<!DOCTYPE html>
<html lang="bn">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Python Playground</title>
  {CSS}
</head>
<body>
  <h1>🐍 Python Playground</h1>
  <p>পুরো যাত্রা: <b>HTML form → POST → Python variable → ফল আবার এখানে</b>।
     কোনো framework নেই — খাঁটি Python stdlib।</p>

  <div class="card">
    <h3>১. প্রশ্ন → উত্তর → আউটপুট</h3>
    <form method="POST" action="/quiz">
      <label>প্রশ্ন (question)</label>
      <input name="question" placeholder="যেকোনো প্রশ্ন লেখো" required>
      <label>উত্তর (answer)</label>
      <input name="answer" placeholder="উত্তর লেখো" required>
      <button>Python-কে দাও</button>
    </form>
    {quiz_html}
  </div>

  <div class="card">
    <h3>২. নিজের Array বানাও</h3>
    <form method="POST" action="/array">
      <label>কমা দিয়ে সংখ্যা লেখো (Python এগুলো দিয়ে list বানাবে)</label>
      <input name="numbers" placeholder="যেমন: 5, 3, 9, 1, 7" required>
      <button>List বানাও</button>
    </form>
    {array_html}
  </div>

  <p style="color: gray; font-size: 13px;">
    terminal-এ প্রতিটা request লগ দেখা যাচ্ছে (Express-এর মতোই) — Ctrl+C দিয়ে বন্ধ।
  </p>
</body>
</html>"""


# ---------- Server (Node-এর http.createServer + Express-এর routing দুটোই) ----------
class Handler(BaseHTTPRequestHandler):

    # Express-এর app.get("/") — browser পেজ চাইলে
    def do_GET(self):
        self._send(page())

    # Express-এর app.post("/quiz"), app.post("/array") — form submit হলে
    def do_POST(self):
        # PHP-র $_POST-এর পেছনের কাজ: body-র কাঁচা ডাটা নিজে পড়ি
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        # "question=Hi&answer=5" → {"question": ["Hi"], "answer": ["5"]}
        data = parse_qs(body)

        if self.path == "/quiz":
            self._send(page(quiz_html=quiz_result(data)))
        elif self.path == "/array":
            self._send(page(array_html=array_result(data)))
        else:
            self._send(page(), status=404)

    # Node-এর: res.writeHead(200, {"Content-Type": "text/html"}); res.end(html)
    def _send(self, html, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))


# এই block-এর মানে: ফাইলটা সরাসরি run করলেই (python playground.py) server চালু হবে
if __name__ == "__main__":
    print(f"🐍 চালু! browser-এ খোলো: http://localhost:{PORT}")
    print("   বন্ধ করতে: Ctrl+C")
    # 127.0.0.1 = শুধু নিজের কম্পিউটার থেকে ঢোকা যাবে (সেফটি)
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
