# ═══════════════════════════════════════════════════════════════
# 🛒 মিনি দোকান — Flask দিয়ে multiple route-এর আসল প্রজেক্ট
#
# আগের playground.py ছিল এক পেজের জিনিস। এটা একটা সত্যিকারের ছোট ওয়েবসাইট:
#   আলাদা URL = আলাদা পেজ, navbar দিয়ে ব্রাউজিং — Express-এ app.get("/about")
#   দিয়ে যেমন করতে, Flask-এ @app.route("/about") দিয়ে হয়।
#
# একটাই থিম: একটা অনলাইন দোকান। প্রতিটা পেজে দোকানের একেকটা কাজ,
# আর প্রতিটা কাজ শেখায় Python-এর একেকটা জিনিস:
#   /variables → variable      /list → list (JS-এর array)
#   /dict      → dict (JS object)   /function → function
#   /loop      → for loop (JS-এর forEach/map)
#
# চালাও (venv-এ flask আগেই install করা আছে):
#   source .venv/bin/activate
#   python ml/learn_site/app.py
# দেখো: http://localhost:5001
#
# কেন 5001? Flask-এর default 5000। 3000-এ playground.py চললে ধাক্কা লাগবে —
# আলাদা port দিলে দুটো app একসাথেও চালাতে পারবা।
# ═══════════════════════════════════════════════════════════════

from flask import Flask
from html import escape

# const app = express()
app = Flask(__name__)

PORT = 5001


# ─────────────────────────────────────────────────────────────
# দোকানের হিসাবের function গুলো। আসল প্রজেক্টে এগুলো আলাদা utils
# ফাইলে রাখতাম — শেখার সুবিধার জন্য এই ফাইলেই রাখলাম।
#
# JS:  const calculateTotal = (prices, vatRate = 0.05) => ...
# PY:  def calculate_total(prices, vat_rate=0.05): + indent + return
# ─────────────────────────────────────────────────────────────
def calculate_total(prices, vat_rate=0.05):   # default মান = JS-এর default parameter
    subtotal = sum(prices)
    vat = subtotal * vat_rate
    return round(subtotal + vat, 2)


def apply_discount(price, percent):
    return price - (price * percent / 100)


# ---------- CSS (f-string-এর বাইরে — CSS-এর {} আলাদা মানে বোঝায়) ----------
CSS = """<style>
  body { font-family: system-ui, sans-serif; max-width: 760px; margin: 0 auto;
         padding: 0 16px 48px; background: #f6f8fa; color: #222; }
  nav { background: #0d1117; padding: 14px 22px; border-radius: 0 0 12px 12px; }
  nav a { color: #7ee787; text-decoration: none; margin-right: 18px; font-weight: 600; }
  nav a:hover { color: #fff; }
  h1 { margin-top: 28px; }
  .card { background: #fff; padding: 20px 24px; margin: 16px 0; border-radius: 10px;
          border: 1px solid #ddd; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
  pre { background: #0d1117; color: #7ee787; padding: 14px; border-radius: 8px;
        overflow-x: auto; font-size: 14px; line-height: 1.7; }
  table { border-collapse: collapse; width: 100%; margin: 10px 0; }
  th, td { border: 1px solid #ddd; padding: 8px 12px; text-align: left; font-size: 14px; }
  th { background: #f0f3f6; }
  .js { background: #fff8e1; border-left: 4px solid #f0c040; padding: 10px 14px;
        border-radius: 6px; font-size: 14px; line-height: 1.7; }
  .js code { background: #fff3cd; padding: 2px 6px; border-radius: 4px; }
  .green { color: #1a7f37; font-weight: bold; }
</style>"""


# ---------- সব পেজের সাধারণ খোলস ----------
# Express-এ layout.ejs / React-এ Layout component যে কাজ করে — একটা function
# দিয়ে করলাম: প্রতিটা route শুধু নিজের body পাঠায়, খোলস একবারই লেখা।
def layout(title, body):
    return f"""<!DOCTYPE html>
<html lang="bn">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} — মিনি দোকান</title>
  {CSS}
</head>
<body>
  <nav>
    <a href="/">🏠 হোম</a>
    <a href="/variables">Variables</a>
    <a href="/list">List</a>
    <a href="/dict">Dict</a>
    <a href="/function">Function</a>
    <a href="/loop">Loop</a>
  </nav>
  {body}
  <p style="text-align: center; color: gray; font-size: 13px;">
    প্রতিবার পেজে ঢুকলে terminal-এ <b>GET /list 200</b>-এর মতো লগ আসে — Express-এর মতোই।
    Ctrl+C দিয়ে বন্ধ।
  </p>
</body>
</html>"""


# ---------- কোড + ফল জোড়া হয়ে দেখানোর যন্ত্র (playground.py থেকে চেনা যাবে) ----------
def repl(rows):
    lines = []
    for code, out in rows:
        lines.append(f">>> {code}")
        if out != "":
            lines.append(str(out))
    return "<pre>" + escape("\n".join(lines)) + "</pre>"


# ══════════════ ১. হোম — Express: app.get("/", ...) ══════════════
@app.route("/")
def home():
    body = f"""
  <h1>🛒 মিনি দোকান</h1>
  <div class="card">
    <p>একটাই থিম — <b>একটা অনলাইন দোকান</b>। প্রতিটা পেজ দোকানের একেকটা কাজ দেখায়,
    আর প্রতিটা কাজ শেখায় Python-এর একেকটা টুল। Navbar দিয়ে ঘুরে ঘুরে দেখো।</p>
  </div>
  <div class="card">
    <h3>🔤 <a href="/variables">Variables</a> — একটা product-এর তথ্য</h3>
    <p>নাম, দাম, stock — সব রাখা হয় variable-এ, আর বাক্য বানায় f-string।</p>
  </div>
  <div class="card">
    <h3>📚 <a href="/list">List</a> — কার্টের সব দাম একসাথে</h3>
    <p>মোট বিল, গড়, সবচেয়ে সস্তা product — list (JS-এর array)-এর কাজ।</p>
  </div>
  <div class="card">
    <h3>🗂️ <a href="/dict">Dict</a> — একটা product-এর পুরো প্রোফাইল</h3>
    <p>API/JSON-এ ডাটা যেমন দেখায় — Python-এ সেটা dict (JS-এর object)।</p>
  </div>
  <div class="card">
    <h3>🧮 <a href="/function">Function</a> — বিলের হিসাব বারবার চালানো</h3>
    <p>VAT, ছাড় — একবার লিখে সব জায়গায় ব্যবহার করা।</p>
  </div>
  <div class="card">
    <h3>🔁 <a href="/loop">Loop</a> — পুরো ক্যাটালগ এক পেজে</h3>
    <p>product list থেকে HTML table বানানো — আসল ওয়েবের কাজ (React-এর .map)।</p>
  </div>"""
    return layout("হোম", body)


# ══════════════ ২. /variables — Express: app.get("/variables", ...) ══════════════
@app.route("/variables")
def variables_page():
    # দোকানের কাজ: একটা product-এর তথ্য রাখা
    # JS: const name = "iPhone 15"; const price = 125000;
    name = "iPhone 15"
    price = 125000            # টাকা
    quantity = 2
    in_stock = True           # capital T!

    total = price * quantity
    sentence = f"{name} {quantity}টার দাম {total:,} টাকা"   # template literal-এর মতো

    rows = [
        ('name = "iPhone 15", price = 125000, quantity = 2', "← তিনটা variable (let/const লাগে না)"),
        ("total = price * quantity", f"{total:,} টাকা"),
        ('sentence = f"{name} {quantity}টার দাম {total:,} টাকা"', sentence),
        ("in_stock = True", in_stock),
        ("in_stock and quantity > 0", in_stock and quantity > 0),
    ]
    body = f"""
  <h1>🔤 Variables — একটা product-এর তথ্য</h1>
  <div class="card">
    <h3>আসল ফল — variable দিয়ে বানানো product কার্ড:</h3>
    <p>📦 <b>{name}</b> — {price:,} টাকা × {quantity}টা =
       <span class="green">{total:,} টাকা</span></p>
    <p>Stock আছে? {'✅ হ্যাঁ' if in_stock else '❌ না'}</p>
  </div>
  <div class="card">
    <h3>Python-এর ভেতরে কী হলো:</h3>
    {repl(rows)}
    <div class="js">💡 JS-এ: <code>const name = "iPhone 15"</code> → Python-এ শুধু
    <code>name = "iPhone 15"</code>। আর <code>&amp;&amp;</code>-এর বদলে <code>and</code>,
    <code>||</code>-এর বদলে <code>or</code>।</div>
  </div>"""
    return layout("Variables", body)


# ══════════════ ৩. /list — Express: app.get("/list", ...) ══════════════
@app.route("/list")
def list_page():
    # দোকানের কাজ: কার্টের সব দাম এক list-এ রাখা
    # JS: const prices = [125000, 45000, 2500]; prices.push(15000);
    prices = [125000, 45000, 2500]
    prices.append(15000)      # push-এর মতো — নতুন জিনিস ঢুকল

    bill = sum(prices)

    rows = [
        ("prices = [125000, 45000, 2500]", "← কার্টের দামগুলো (JS-এর array)"),
        ("prices.append(15000)", prices),
        ("len(prices)", f"{len(prices)}টা জিনিস"),
        ("sum(prices)", f"{bill:,} টাকা — মোট বিল"),
        ("sum(prices) / len(prices)", f"গড়: {sum(prices) / len(prices):,.0f} টাকা"),
        ("min(prices), max(prices)", f"{min(prices):,} আর {max(prices):,} টাকা"),
        ("sorted(prices)", sorted(prices)),
        ("sorted(prices)[:2]  # সবচেয়ে সস্তা ২টা", sorted(prices)[:2]),
        ("prices[-1]  # শেষে ঢোকানোটা — JS-এ নেই!", prices[-1]),
        ("prices[1:3]  # ২য় ও ৩য়টা — JS-এর .slice(1, 3)", prices[1:3]),
    ]

    # রসিদ বানাতে একটা ছোট loop লাগবে — ওটা /loop পেজের বিষয়,
    # এখানে একটু চুরি করে আগে ব্যবহার করে ফেললাম 😄
    receipt_rows = ""
    for i, p in enumerate(prices, start=1):
        receipt_rows += f"<tr><td>জিনিস {i}</td><td>{p:,} টাকা</td></tr>"

    body = f"""
  <h1>📚 List — কার্টের সব দাম একসাথে</h1>
  <div class="card">
    <h3>আসল ফল — রসিদ:</h3>
    <table>
      <tr><th>কার্টের জিনিস</th><th>দাম</th></tr>
      {receipt_rows}
      <tr><td></td><td><b>মোট: {bill:,} টাকা</b></td></tr>
    </table>
  </div>
  <div class="card">
    <h3>Python-এর ভেতরে কী হলো:</h3>
    {repl(rows)}
    <div class="js">💡 JS-এ: <code>push</code> → <code>append</code>,
    <code>.length</code> → <code>len()</code>,
    <code>.slice(1, 3)</code> → <code>prices[1:3]</code>।
    আর negative index (<code>prices[-1]</code>) JS-এ নেই — Python-এর রোমাঞ্চ!</div>
  </div>"""
    return layout("List", body)


# ══════════════ ৪. /dict — Express: app.get("/dict", ...) ══════════════
@app.route("/dict")
def dict_page():
    # দোকানের কাজ: একটা product-এর পুরো প্রোফাইল — API/JSON-এ যেমন আসে
    # JS: const product = { name: "iPhone 15", price: 125000, ... };
    product = {
        "name": "iPhone 15",
        "price": 125000,
        "stock": 12,
        "tags": ["electronics", "apple"],
        "seller": {"name": "জুয়েল ইলেকট্রনিক্স", "city": "ঢাকা"},   # object-এর ভেতর object
    }

    rows = [
        ('product["name"]  # JS: product.name', product["name"]),
        ('product["price"]', f"{product['price']:,} টাকা"),
        ('product["stock"]', product["stock"]),
        ('product["seller"]["city"]  # nested — JS: product.seller.city', product["seller"]["city"]),
        ('product["tags"][0]', product["tags"][0]),
        ('product.get("color", "দেওয়া নেই")  # JS: product.color ?? "দেওয়া নেই"',
         product.get("color", "দেওয়া নেই")),
        ('"name" in product  # key আছে কি না', "name" in product),
        ("list(product.keys())", list(product.keys())),
        ("len(product)", f"{len(product)}টা key"),
    ]
    body = f"""
  <h1>🗂️ Dict — একটা product-এর পুরো প্রোফাইল</h1>
  <div class="card">
    <p>List হলো দামের সারি, dict হলো <b>নাম-দেওয়া আলমারি</b> —
    key দিয়ে ঢুকলে value পাও। API-র JSON-এর সাথে Python dict প্রায় একই জিনিস।</p>
  </div>
  <div class="card">
    <h3>Python-এর ভেতরে কী হলো:</h3>
    {repl(rows)}
    <div class="js">💡 JS-এ: <code>product.name</code> → Python-এ <code>product["name"]</code>
    (নাম দিয়ে access)। <code>.get("color", "default")</code> = JS-এর
    <code>product.color ?? "default"</code> — key না থাকলেও error নয়।</div>
  </div>"""
    return layout("Dict", body)


# ══════════════ ৫. /function — Express: app.get("/function", ...) ══════════════
@app.route("/function")
def function_page():
    # দোকানের কাজ: checkout-এর হিসাব — ফাইলের উপরের calculate_total আর
    # apply_discount function দুটো চালানো হচ্ছে
    cart = [125000, 45000, 2500, 15000]

    subtotal = calculate_total(cart, vat_rate=0)   # VAT ছাড়া
    with_vat = calculate_total(cart)               # default 5% VAT
    final = apply_discount(with_vat, 10)           # 10% ছাড়

    rows = [
        ("cart = [125000, 45000, 2500, 15000]", "← কার্ট"),
        ("calculate_total(cart, vat_rate=0)", f"{subtotal:,.0f} টাকা"),
        ("calculate_total(cart)  # VAT default 5%", f"{with_vat:,.0f} টাকা"),
        ("apply_discount(with_vat, 10)  # 10% ছাড়", f"{final:,.0f} টাকা"),
    ]
    body = f"""
  <h1>🧮 Function — হিসাব একবার লিখে বারবার চালানো</h1>
  <div class="card">
    <h3>আসল ফল — checkout রসিদ:</h3>
    <p>কার্টে {len(cart)}টা জিনিস</p>
    <p>VAT ছাড়া: {subtotal:,.0f} টাকা</p>
    <p>VAT (5%) যোগে: {with_vat:,.0f} টাকা</p>
    <p>10% ছাড়-সহ চূড়ান্ত দাম: <span class="green">{final:,.0f} টাকা</span></p>
  </div>
  <div class="card">
    <h3>ফাংশন দুটো (ফাইলের উপরে লেখা আছে):</h3>
    <pre>def calculate_total(prices, vat_rate=0.05):
    subtotal = sum(prices)
    vat = subtotal * vat_rate
    return round(subtotal + vat, 2)

def apply_discount(price, percent):
    return price - (price * percent / 100)</pre>
    <h3>Python-এর ভেতরে কী হলো:</h3>
    {repl(rows)}
    <div class="js">💡 JS-এ: <code>const calculateTotal = (prices, vatRate = 0.05) =&gt; ...</code>
    — Python-এ <code>def</code> দিয়ে শুরু, ভেতরের অংশ ব্র্যাকেট দিয়ে না
    <b>৪ স্পেস indent</b> দিয়ে বোঝায়, আর <code>return</code> একই কাজ করে।</div>
  </div>"""
    return layout("Function", body)


# ══════════════ ৬. /loop — Express: app.get("/loop", ...) ══════════════
@app.route("/loop")
def loop_page():
    # দোকানের কাজ: পুরো ক্যাটালগ list-এ আছে → HTML table বানাতে হবে
    # list-এর ভেতর dict — আসল দুনিয়ার ডাটা এমনই আসে
    products = [
        {"name": "iPhone 15", "price": 125000},
        {"name": "AirPods", "price": 18000},
        {"name": "ফোন কভার", "price": 900},
        {"name": "চার্জার", "price": 2500},
    ]

    # আসল ওয়েবের কাজ: list → HTML। React/Express-এ .map() যা করে,
    # Python-এ for loop তা-ই করে। প্রতিটা product = একটা <tr>
    rows_html = ""
    for i, product in enumerate(products, start=1):   # forEach-এর index-ওয়ালা ভাই
        rows_html += f"<tr><td>{i}</td><td>{product['name']}</td><td>{product['price']:,} টাকা</td></tr>"

    # হিসাবও loop দিয়ে — JS: products.forEach(p => total += p.price)
    total = 0
    for product in products:
        total += product["price"]

    # range: ১ থেকে ৫ — JS: for (let i = 1; i <= 5; i++)
    stars = ""
    for n in range(1, 6):
        stars += "⭐"

    rows = [
        ("products = [ ৪টা product, প্রতিটা একটা dict ]", "← list-এর ভেতর dict"),
        ("for i, product in enumerate(products, start=1):", "→ প্রতিটা product নম্বরসহ একবার করে আসে"),
        ("for product in products: total += product['price']", f"{total:,} টাকা"),
        ("for n in range(1, 6):", stars),
        ('[p["price"] for p in products]  # list comprehension — .map()-এর আত্মীয়',
         [p["price"] for p in products]),
    ]
    body = f"""
  <h1>🔁 Loop — পুরো ক্যাটালগ এক পেজে</h1>
  <div class="card">
    <h3>আসল ফল — এই পুরো টেবিলটাই উপরের for loop দিয়ে বানানো:</h3>
    <table>
      <tr><th>#</th><th>জিনিস</th><th>দাম</th></tr>
      {rows_html}
      <tr><td></td><td><b>মোট</b></td><td><b>{total:,} টাকা</b></td></tr>
    </table>
  </div>
  <div class="card">
    <h3>Python-এর ভেতরে কী হলো:</h3>
    {repl(rows)}
    <div class="js">💡 JS-এ: <code>products.forEach((p, i) =&gt; ...)</code> বা
    <code>products.map(p =&gt; ...)</code> → Python-এ <code>for item in list:</code>।
    React-এ table-এর row যেমন <code>.map()</code> দিয়ে বানাও — এখানে for দিয়ে, একই জিনিস।</div>
  </div>"""
    return layout("Loop", body)


# এই block: ফাইলটা সরাসরি run হলেই (python app.py) server চালু হবে
if __name__ == "__main__":
    print(f"🛒 মিনি দোকান চালু! browser-এ খোলো: http://localhost:{PORT}")
    print("   বন্ধ করতে: Ctrl+C")
    app.run(port=PORT, debug=True)   # debug=True → nodemon-এর মতো auto-reload
