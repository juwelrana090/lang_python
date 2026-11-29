# Flask → ML: মিনি দোকান থেকে মেশিন লার্নিং 🚂🤖

> 📋 **Notion-এ নেওয়ার নিয়ম (আগের মতোই):** Notion-এ "Phase 1" পেজের ভেতরে নতুন একটা sub-page খোলো
> (নাম দাও: "Flask প্রজেক্ট + ML প্ল্যান") → এই ফাইলের পুরোটা copy → paste।
> Notion নিজেই heading, table, code block, checkbox সব বানিয়ে নেবে।
> প্রজেক্ট ফোল্ডার: `~/Dev/python/dev_start`

---

## ১. প্রজেক্ট: মিনি দোকান 🛒

একটাই থিম — **একটা অনলাইন দোকান**। প্রতিটা পেজ দোকানের একেকটা আসল কাজ দেখায়,
আর প্রতিটা কাজ শেখায় Python-এর একেকটা জিনিস। PHP/Node-এর মতোই: URL বদলালে পেজ বদলায়।

**চালানো:**

```bash
cd ~/Dev/python/dev_start
source .venv/bin/activate        # প্রতিবার নতুন terminal খুললে
python ml/learn_site/app.py
```

Browser-এ: **http://localhost:5001**

**কেন port 5001?** Flask-এর default 5000। আর 3000-এ আগের `app.py` / `playground.py` চললে
ধাক্কা লাগত। আলাদা port দিলে পুরনো আর নতুন দুটো server একসাথেও চালাতে পারো।

**Route ম্যাপ:**

| Route | দোকানের কাজ | Python-এর বিষয় |
|---|---|---|
| `/` | দোকানের ফ্রন্ট পেজ (৬টা লিংক) | — |
| `/variables` | একটা product-এর তথ্য | variable, f-string, `True`/`False` |
| `/list` | কার্টের রসিদ | list (JS array), `sum`/`len`/`sorted` |
| `/dict` | product-এর পুরো প্রোফাইল | dict (JS object), `.get()`, nested |
| `/function` | checkout-এর হিসাব | function, default parameter |
| `/loop` | পুরো ক্যাটালগের টেবিল | for loop, `enumerate`, `range` |

সোর্স ফাইল: `ml/learn_site/app.py` — পুরো ওয়েবসাইটটা এই একটা ফাইলেই।

---

## ২. একটা ক্লিকের পেছনে ৫টা ধাপ (সবচেয়ে জরুরি সেকশন!)

Navbar-এ "List"-এ ক্লিক করলে কী হয়? ধাপে ধাপে:

1. **Browser request পাঠায়:** `GET /list` — কারণ navbar-এর link-টা `<a href="/list">`
2. **Flask নিজের route টেবিল দেখে** — Express-এর routing টেবিলের মতোই:
   `{"/": home, "/variables": variables_page, "/list": list_page, ...}` —
   এই টেবিলটা তৈরি হয় `@app.route(...)` লাইনগুলো থেকে।
3. **Match পেলে function ডাকে:** `/list` → `list_page()` চলে
4. **Function কাজ করে:** list বানায়, হিসাব করে, HTML string বানিয়ে `return` করে
5. **Flask ওই string browser-কে দেয়** → browser HTML রেন্ডার করে → তুমি পেজ দেখো

**নিজের চোখে প্রমাণ:** server চালু রেখে একবার ক্লিক করো, terminal-এ তাকাও —

```
127.0.0.1 - - [29/Nov/2026] "GET /list 200" -
```

`200` = Express-এর মতোই "সব ঠিক আছে" status code। **প্রতিটা ক্লিকে একটা নতুন লাইন** —
মানে প্রতিটা ক্লিক = একটা request = function-টা আবার চলল।

🎯 **কনফিউশন কাটানোর বাক্য:** পেজটা কোথাও রাখা/সেভ করা **নেই**। প্রতিবার ক্লিক করলে
Python function-টা নতুন করে চলে আর HTML বানিয়ে দেয়। PHP-তে যেমন প্রতি request-এ
script আবার execute হয় — Flask-এও ঠিক তাই। "লাইভ বানানো পেজ", "সেভ করা ফাইল" না।

---

## ৩. এই প্রজেক্টটা নিজে বানানো শিখি

### ধাপ ১ — প্রথম ৮ লাইনের app

```python
from flask import Flask

app = Flask(__name__)                # ① const app = express()

@app.route("/")                      # ② app.get("/", ...) — URL টেবিলে নাম লেখা
def home():                          # ③ ওই URL-এ কোন function বসবে
    return "<h1>আমার দোকান</h1>"      # ④ res.send(...) — এটাই browser পায়

if __name__ == "__main__":           # ⑤ ফাইলটা সরাসরি run হলে নিচের লাইন চলবে
    app.run(port=5001, debug=True)   # ⑥ app.listen(5001) + nodemon
```

লাইন বাই লাইন **কেন:**

- **①** `Flask(__name__)` = app object। Express-এর মতো এটাই route টেবিল জমা রাখে।
- **②** `@app.route(...)`-কে **decorator** বলে — function-এর উপরে বসে বলে দেয়
  "নিচের function-টা এই URL-এর"। Express-এ URL আর function একই লাইনে; Flask দুই লাইনে ভাগ করে।
- **④** JS-এ `return` কখনো response পাঠায় না — Flask-এ **return-ই response**।
  `res.send()` লাগে না, `res` object-ই নেই — ফাইল ছোট হয়।
- **⑤** মানে "এই ফাইলকে main হিসেবে run করলে"। অন্য ফাইল থেকে import করলে server চালু হবে না।
- **⑥** `debug=True` = nodemon: কোড save করলে server নিজেই restart করে।

### ধাপ ২ — দ্বিতীয় route (route টেবিল বোঝা)

```python
@app.route("/about")
def about():
    return "<h1>আমাদের দোকান ২০১৫ সাল থেকে...</h1>"
```

Save → browser-এ `localhost:5001/about` — পেজ এসে গেল। এখন টেবিলে ২টা entry।
**নতুন পেজ = নতুন function + উপরে একটা decorator।** ব্যস, এইটাই পুরো নিয়ম।

### ধাপ ৩ — নিজের route বানানোর রেসিপি (৩ ধাপ, মুখস্থ রাখো)

1. Function লেখো — কী দেখাতে চাও `return` করো
2. Function-এর উপরে decorator বসাও: `@app.route("/তোমার-নাম")`
3. `layout()`-এর navbar-এ একটা link যোগ করো: `<a href="/তোমার-নাম">নাম</a>`

Save করলেই `debug=True`-এর কারণে server auto-restart — browser শুধু refresh।

### ধাপ ৪ — `layout()`: সব পেজের সাধারণ খোলস

Navbar, CSS, footer তো সব পেজে এক — তাই সেটা `layout()` function-এ একবারই লেখা।
প্রতিটা route শুধু নিজের body পাঠায়: `return layout("List", body)`।

Express-এ `layout.ejs`, React-এ `<Layout>` component যা করে — একটা Python function
দিয়েই করলাম। নতুন পেজ বানালে navbar/CSS আবার লিখতে হয় না।

---

## ৪. প্রতিটা পেজের ভেতরে কী হচ্ছে (সংক্ষেপে)

| পেজ | ভেতরের কাজ | JS-এর মিল |
|---|---|---|
| `/variables` | `name`, `price`, `quantity`, `in_stock` variable → product কার্ড → "কোড → ফল" সারি | `let/const` লাগে না, `True` capital, `and/or` |
| `/list` | `prices = [125000, 45000, 2500]` → `append(15000)` → sum/len/min/max/sorted → রসিদ টেবিল | `push`, `.length`, `.slice(1,3)` → `prices[1:3]` |
| `/dict` | product-এর প্রোফাইল dict — key দিয়ে access, `.get()` default সহ, nested dict, `in` | `product.name` → `product["name"]`, `??` → `.get()` |
| `/function` | `calculate_total(cart)` — VAT ছাড়া ১৮৭,৫০০ → default 5% VAT ১৯৬,৮৭৫ → 10% ছাড় ১৭৭,১৮৭.৫ | arrow function + default parameter |
| `/loop` | ৪টা product (list-এর ভেতর dict) → **for loop দিয়ে HTML টেবিল** | `forEach` / React-এর `.map()` |

**`/loop` পেজটা সবচেয়ে জরুরি** — কারণ এখানে আসল ওয়েবের কাজটা হয়েছে:
ডাটা (list) → HTML (table rows)। ML-এর Flask পেজে হুবহু এই pattern আবার ব্যবহার হবে।

---

## ৫. এবার ML: জিনিসটা কী?

মানুষ উদাহরণ দেখে শেখে — machine-ও তাই। **বাংলা বাস্তব উদাহরণ: ঢাকার ফ্ল্যাটের দাম।**

| বাসার size (sq ft) | দাম (লাখ টাকা) |
|---|---|
| 1000 | 50 |
| 1500 | 70 |
| 2000 | 90 |
| 2500 | 110 |

মানুষ এক নজরে বলে: "প্রতি 500 sq ft-এ ২০ লাখ করে বাড়ে।" তাহলে 1200 sq ft → আনাময় **~৫৮ লাখ**।

**ML-এর কাজ ঠিক এটাই:** উদাহরণগুলো (data) থেকে নিয়মটা নিজে বের করা,
তারপর নতুন প্রশ্নের উত্তর দেওয়া।

**৩টা শব্দ মুখস্থ করো — এই ৩টাই পুরো ML:**

| শব্দ | মানে | কোড |
|---|---|---|
| **Input / feature (X)** | যা দিয়ে ভবিষ্যদ্বাণী করবে (এখানে: sq ft) | `areas` |
| **Train (fit)** | উদাহরণ দেখে নিয়ম শেখা | `model.fit(areas, prices)` |
| **Predict** | শেখা নিয়ম দিয়ে নতুন প্রশ্নের উত্তর | `model.predict([[1200]])` |

**JS দিয়ে ভাবো:** JS-এ `Math` function আগে থেকে লেখা থাকে, তুমি শুধু চালাও।
ML-এ function-টা কেউ লিখে দেয় না — কোডই ডাটা থেকে function-টা **নিজে বানিয়ে ফেলে**।
`fit` = function বানানোর ধাপ, `predict` = বানানো function চালানো।

---

## ৬. ML-এর আউটপুট দেখতে কেমন? (তোমার সরাসরি প্রশ্নের উত্তর)

ML কোনো জাদু করে না — `predict()` ও একটা value `return` করে, তোমার function-এর মতোই।
কী ধরনের ML, তার উপর আউটপুটের চেহারা:

| ML-এর ধরন | প্রশ্ন | আউটপুট দেখায় |
|---|---|---|
| **Regression** (দাম/সংখ্যা ভবিষ্যদ্বাণী) | "১২০০ sq ft বাসার দাম?" | সংখ্যা, তবে array-র ভেতর: `[58.]` |
| **Classification** (দল বাছাই) | "এই mail spam না normal?" | লেবেল + ভরসা: `spam (93%)` |
| **Recommendation** | "এই ক্রেতা আর কী কিনবে?" | list: `["চার্জার", "ফোন কভার", ...]` |

**সবচেয়ে বেশি কনফিউশন হয় `[58.]` দেখে — কেন শুধু 58 না?**
কারণ `predict()` একসাথে অনেকগুলো প্রশ্ন নিতে পারে (`[[1200], [1800]]` দিলে ২টা বাসার দাম) —
তাই উত্তরও array। একটা চাইলে JS-এর মতোই `[0]` দিয়ে বের করো: `result[0]` → `58.0`।

**Browser-এ দেখানোর নিয়ম:** ব্যাকএন্ডে আউটপুট যত সাদামাটি (সংখ্যা/array) হোক,
তুমি সেটাকে HTML-এ সাজিয়ে পাঠাও — তোমার প্রতিটা পেজে যেমন করছো:

```python
f"<h1>{area} sq ft বাসার দাম ≈ {result[0]:.1f} লাখ টাকা</h1>"
# ব্যাকএন্ডে [58.0] → স্ক্রিনে সুন্দর বাংলা বাক্য
```

---

## ৭. আসল ML কোড — মাত্র ৭ লাইন (আজই চালানো যায়)

আগে venv-এ একবার install: `pip install scikit-learn`। তারপর:

```python
from sklearn.linear_model import LinearRegression   # ① রেডি-মেড model import

areas  = [[1000], [1500], [2000], [2500]]            # ② Input (X)
prices = [50, 70, 90, 110]                           # ③ Output (y)

model = LinearRegression()                           # ④ খালি model বানালাম
model.fit(areas, prices)                             # ⑤ শেখানো — এইখানেই "ML"

print(model.predict([[1200]]))                       # ⑥ [58.] — ভবিষ্যদ্বাণী!
```

**কেন এত কম কোড?** কঠিন গণিতটা (regression) scikit-learn-এর ভেতরে লেখা আছে —
npm-এ package এনে ব্যবহার করার মতোই। আমাদের কাজ শুধু ডাটা দেওয়া আর `fit` চালানো।

**`[[1000], [1500]]` — এত ব্র্যাকেট কেন?**
scikit-learn ডাটা চায় **টেবিল আকারে**: বাইরের list = সব row (প্রতিটা বাসা),
ভেতরের প্রতিটা list = এক row-র column গুলো (এখানে ১টাই column: sq ft)।
JS-এ ভাবো: `rows.map(sqft => [sqft])`। `predict([[1200]])`-ও একই নিয়মে
"১টা row-র টেবিল" — তাই উত্তরও array-তে: `[58.]`।

---

## ৮. Flask + ML: browser দিয়ে ইনপুট/আউটপুট ম্যানেজ করা

তুমি ইতিমধ্যে দুটো জিনিস আলাদা করে শিখেছো:

- **form → POST → Python** (playground.py-তে)
- **multiple route, multiple পেজ** (মিনি দোকানে)

ML পেজ হলো এই দুটোর জোড়া — মাঝখানে শুধু `predict()` বসে:

```
[ Browser: form-এ 1200 লিখে submit ]
        │  POST /predict
        ▼
[ Flask route: request.form["area"] → "1200" (string) → int() → 1200 ]
        ▼
[ model.predict([[1200]]) → [58.] ]          ← এখানেই ML
        ▼
[ return f"...দাম {result[0]:.1f} লাখ..." ]  ← সংখ্যা থেকে HTML বাক্য
        ▼
[ Browser-এ ফল দেখা ]
```

পুরো কোড (~২৫ লাইন) — পরে আমরা এটাই বানাবো:

```python
from flask import Flask, request                  # request = নতুন import
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# ① TRAIN — route-এর বাইরে, একবারই, server চালু হওয়ার সময়।
#    কেন বাইরে? ড্রাইভারকে একবার রাস্তা শেখাও — প্রতি যাত্রায় আবার
#    শেখাও না। route-এর ভেতরে বসালে প্রতিটা request-এ আবার train হতো।
areas  = [[1000], [1500], [2000], [2500]]
prices = [50, 70, 90, 110]
model = LinearRegression()
model.fit(areas, prices)                          # ← শেখা এখানে শেষ

@app.route("/")
def form():
    return """<h1>🏠 বাসার দাম জানো</h1>
    <form method="POST" action="/predict">
      <input name="area" placeholder="বাসার size (sq ft)" required>
      <button>দাম বলো</button>
    </form>"""

# ② PREDICT — প্রতিটা form submit-এ চলে।
#    methods না দিলে Flask শুধু GET ধরে — POST ঢুকতে পারে না।
#    (Express-এ app.get আর app.post আলাদা — Flask-এ এভাবে বলে দিতে হয়)
@app.route("/predict", methods=["POST"])
def predict():
    raw = request.form["area"]        # PHP-র $_POST["area"] — এক লাইনেই!
    area = int(raw)                   # form-এর সব জিনিস string আসে → সংখ্যা বানালাম
    result = model.predict([[area]])  # [[ ]] — মনে আছে? টেবিলের ১টা row
    return f"<h1>{area} sq ft বাসার দাম ≈ {result[0]:.1f} লাখ টাকা</h1>"

if __name__ == "__main__":
    app.run(port=5001, debug=True)
```

**লাইনগুলোর কেন:**

- **`request.form["area"]`** — playground.py-তে যে কাজটা নিজে হাতে করেছিলে
  (`Content-Length` পড়া → `rfile.read` → `parse_qs`) Flask সেটা এই এক লাইনে করে দেয়।
  ভেতরে হুবহু একই কাজ চলে — উপরে শুধু সুবিধার একটা চাদর পাতা আছে।
- **`int(raw)`** — HTML form থেকে সব জিনিস **string** হয়ে আসে (`"1200"`), গণিতের আগে
  সংখ্যা বানাতে হয়। JS-এর `parseInt()`-এর মতো।
- **`{result[0]:.1f}`** — ফল `58.0` → স্ক্রিনে `58.0` সুন্দর দেখাতে।
  `:,.0f`-এর মতোই format করা — variables পেজে শেখা জিনিস।

🎯 **বড় কথা:** তুমি ইতিমধ্যে পুরো লুপটা জানো। শুধু `calculate_total()`-এর জায়গায়
`model.predict()` বসে। Model-ও আসলে একটা function — পার্থক্য শুধু এইটা:
function-টা তুমি লেখোনি, `fit()` ডাটা থেকে নিজে বানিয়ে নিয়েছে।

---

## ৯. রোডম্যাপ + আজকের কাজ

| ধাপ | কী শিখবো | কোথায় |
|---|---|---|
| ১ | Python basics — variables ✓, list/dict/function/loop | মিনি দোকান (**এখন এখানে**) |
| ২ | class, error handling (try/except), file read/write | পরের সেশন |
| ৩ | NumPy + Pandas — ডাটা নিড়ানি (ML-এর ৮০% কাজ) | এরপর |
| ৪ | scikit-learn — প্রথম model (উপরের ফ্ল্যাট-দাম) | গাইডের §৭ |
| ৫ | Flask + model — browser-এ ML চালানো | গাইডের §৮ |
| ৬ | PyTorch — deep learning | অনেক পরে |

### আজকের কাজ (checklist)

- [ ] মিনি দোকান চালাও, ৬টা পেজ navbar দিয়ে ঘুরে দেখো
- [ ] terminal-এ তাকাও — প্রতিটা ক্লিকে `GET /... 200` লগ আসে (§২-এর প্রমাণ)
- [ ] `/loop` পেজে `products` list-এ নিজের একটা জিনিস যোগ করো (যেমন `{"name": "মাউস", "price": 1200}`) — save → browser-এ দেখো টেবিলে এসে গেছে, মোটও বদলেছে
- [ ] §৩-এর রেসিপি দিয়ে নিজের একটা route বানাও (যেমন `/contact`)
- [ ] এই গাইডটা Notion-এ paste করো
- [ ] Function পেজের হিসাব হাতে মিলাও: 187,500 → VAT 5% → 196,875 → 10% ছাড় → 177,187.5

**সোর্স ফাইল:** `ml/learn_site/app.py` (প্রজেক্ট) · `ml/notes/flask-ml-guide.md` (এই গাইড)
