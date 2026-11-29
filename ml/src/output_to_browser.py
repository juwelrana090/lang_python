# Browser-এ output দেখা — Jupyter/install ছাড়াই (খাঁটি Python)
# আইডিয়া: Python একটা HTML ফাইল বানাবে → browser সেটা display করবে
# JS দিয়ে ভাবো: Python = তোমার backend, browser = শুধু একটা ডিসপ্লে

import webbrowser           # Python-এর built-in module — কিছু install লাগে না
from pathlib import Path

# ---- আগের variables.py-র জিনিসগুলো ----
name = "Juwel"
age = 28

# f-string দিয়ে পুরো HTML পেজ বানাই (JS-এর template literal-এর মতোই)
html = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Python Output</title></head>
<body style="font-family: sans-serif; max-width: 500px; margin: 40px auto;">
  <h1>🐍 Python Output</h1>
  <p>Name: <b>{name}</b> ({len(name)} অক্ষর)</p>
  <p>Upper: <b>{name.upper()}</b></p>
  <p>Age: {age}</p>
  <p>10 // 3 = {10 // 3}</p>
  <p>2 ** 8 = {2 ** 8}</p>
  <p>round(3.14159, 2) = {round(3.14159, 2)}</p>
  <hr>
  <p style="color: gray;">কোড বদলে আবার run করো — পেজটা নতুন value নিয়ে আবার খুলবে</p>
</body>
</html>
"""

# ফাইলটা এই script-এর পাশেই লিখে রাখি, তারপর browser-এ খুলে দিই
out_file = Path(__file__).parent / "output.html"   # Node-এর __dirname-এর মতো
out_file.write_text(html, encoding="utf-8")
webbrowser.open(out_file.as_uri())                 # file:// link বানিয়ে খোলে

print("Browser-এ খুলে দিলাম! (output.html ফাইলটা এই script-এর পাশেই থেকে গেল)")
