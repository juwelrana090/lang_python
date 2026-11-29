# Phase 1 নোট — JS থেকে Python যাত্রা 🐍

> Claude Code-এর সাথে প্রথম দিনের আলোচনার সারসংক্ষেপ। ভুলে গেলে এই পেজটাই খুলবো।
> প্রজেক্ট ফোল্ডার: `~/Dev/python/dev_start`

---

## ১. Environment Setup (একবারই করা)

**Virtual environment (venv) কীন?** প্রতিটা প্রজেক্টের নিজস্ব বাক্স — যেখানের package গুলো শুধু ওই প্রজেক্টে থাকে। JS-এ প্রতিটা প্রজেক্টের নিজের `node_modules` যেমন, Python-এ `.venv` তেমন।

```bash
cd ~/Dev/python/dev_start
python3 -m venv .venv          # একবারই বানানো
source .venv/bin/activate      # প্রতিবার নতুন terminal খুললে
deactivate                     # venv থেকে বের হতে
```

- নাম **`.venv`** রাখার কারণ: VS Code নিজে থেকেই এই নাম খুঁজে নেয়, আর ফোল্ডার hidden থাকে।
- Mac-এ **`python3`** লিখতে হয় (venv-র ভেতরে থাকলে `python`-ও চলে)।
- Activate হলে terminal-এর শুরুতে `(.venv)` দেখাবে — না দেখলে activate হয়নি।

| OS | Activate করার পথ |
|---|---|
| **Mac / Linux** | `source .venv/bin/activate` |
| Windows CMD | `.venv\Scripts\activate` |
| Windows Git Bash | `source .venv/Scripts/activate` |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |

**মনে রাখো:** Mac-এ ফোল্ডারটার নাম `bin`, Windows-এ `Scripts`।

`.gitignore`-এ রাখা দরকার: `.venv/`, `output.html`, `__pycache__/`

---

## ২. Output দেখার ৫টা উপায়

| # | উপায় | কমান্ড | আউটপুট কোথায় |
|---|---|---|---|
| ১ | Terminal | `python3 ml/src/variables.py` | Terminal-এ |
| ২ | HTML ট্রিক (খাঁটি Python) | `python3 ml/src/output_to_browser.py` | Browser-এ (নিজে খুলে যায়) |
| ৩ | Flask (Express-এর মতো) | `python ml/src/app.py` → `localhost:3000` | Browser-এ |
| ৪ | খাঁটি Python server (framework ছাড়া) | `python3 ml/src/playground.py` → `localhost:3000` | Browser-এ |
| ৫ | Jupyter Notebook | `jupyter lab` (বা Colab) | Browser-এ, cell by cell |

**সাজেশন:** শেখার সময় ৫ নম্বরটা সবচেয়ে ভালো (instant feedback)। আসল কাজের সময় ৩ নম্বর।

### Jupyter (একবার install)

```bash
source .venv/bin/activate
pip install jupyterlab
jupyter lab            # browser-এ localhost:8888 খুলবে
```

**Google Colab** (কিছুই install না করে): `colab.research.google.com` → New Notebook। ML library গুলো আগেই বসানো থাকে।

---

## ৩. JS → Python চিটশিট

### Variables

| JavaScript | Python |
|---|---|
| `const name = "Juwel"` | `name = "Juwel"` (let/const লাগে না) |
| `true` / `false` | `True` / `False` (capital!) |
| `null` | `None` |
| `const arr = [1, 2]` | `arr = [1, 2]` (list) |
| `const obj = {a: 1}` | `obj = {"a": 1}` (dict) |

### Strings

| JavaScript | Python |
|---|---|
| `` `Hello ${name}` `` | `f"Hello {name}"` (f-string) |
| `name.length` | `len(name)` (function, property না) |
| `name.toUpperCase()` | `name.upper()` |
| `name.replace("J", "j")` | `name.replace("J", "j")` |

### Numbers

| JavaScript | Python |
|---|---|
| `10 / 3` → 3.333 | `10 / 3` → 3.333 (same) |
| `Math.floor(10 / 3)` | `10 // 3` → 3 |
| `10 % 3` | `10 % 3` |
| `Math.pow(2, 8)` | `2 ** 8` → 256 |
| `Math.round(x)` | `round(3.14159, 2)` → 3.14 (দশমিকও বলা যায়!) |

### Array → List

| JavaScript | Python |
|---|---|
| `arr.length` | `len(arr)` |
| `arr[0]` | `arr[0]` |
| `arr[arr.length - 1]` | `arr[-1]` (negative index — এটা JS-এ নেই!) |
| `arr.slice(1, 3)` | `arr[1:3]` |
| `arr.sort()` | `sorted(arr)` |
| `arr.map(Number)` | `[int(x) for x in raw.split(",")]` |
| `try {} catch {}` | `try: ... except: ...` |

---

## ৪. এই প্রজেক্টের ফাইলগুলো

| ফাইল | কী শেখায় |
|---|---|
| `ml/src/variables.py` | Variables, strings, numbers — JS মিলসহ |
| `ml/src/output_to_browser.py` | Python দিয়ে HTML ফাইল বানিয়ে browser-এ দেখানো |
| `ml/src/app.py` | Flask — Python-এর Express |
| `ml/src/playground.py` | Framework ছাড়া খাঁটি Python দিয়ে web (প্রশ্ন/উত্তর ফর্ম + array playground) |
| `ml/notebooks/01_variables.ipynb` | Jupyter notebook — interactive শেখার জন্য |
| `ml/notes/phase1-notes.md` | এই নোটটাই |

---

## ৫. শেখার নিয়ম (আমার নিজের রুল)

- [ ] শুধু কোড **পড়লে হবে না — চালিয়ে দেখবো**
- [ ] প্রতিটা উদাহরণে **value বদলে আবার run** করবো (যেমন: `2 ** 8` → `2 ** 16`)
- [ ] ভুল করবো ইচ্ছা করে — error পড়াও শেখার অংশ
- [ ] playground-এ নিজে নতুন লাইন যোগ করবো (যেমন `numbers[-2]`, `numbers[2:5]`)
- [ ] শেষে নিজেকে বাংলায় ব্যাখ্যা করবো — না পারলে বুঝিনি

---

## ৬. কমন ভুল (আমি যেগুলো করতে পারি)

1. **নতুন terminal খুলেই `python` চালানো** — venv না activate করে। আগে `(.venv)` আছে কি না দেখবো।
2. `true` লিখে ফেলা (Python-এ `True`)
3. Mac-এ `python` না পাওয়া → `python3` লিখবো
4. Port 3000-এ পুরনো Node app চলতে থাকলে Python server আটকাবে → port বদলাবো
5. f-string-এ CSS/JS লিখলে `{}`-কে `{{}}` লিখতে হয়
6. Terminal-এ error দেখে ভয় না পাওয়া — শেষ লাইনটা পড়লেই মূল কথা পাওয়া যায়

---

## ৭. রোডম্যাপ (Python → ML)

1. **Python basics** — variables ✓ → list, dict, loop, function, class (এখন এখানে)
2. **NumPy + Pandas** — data নিয়ে কাজ (ML-এর ৮০%)
3. **Matplotlib** — graph আঁকা
4. **scikit-learn** — প্রথম ML models
5. **PyTorch / TensorFlow** — deep learning
6. Flask/FastAPI দিয়ে model-এর API বানানো (আমার Express জ্ঞান এখানে কাজে লাগবে!)

---

## ৮. Dependency হিসাব

```bash
pip freeze > requirements.txt        # package.json-এর মতো list বানায়
pip install -r requirements.txt      # নতুন মেশিনে সব বসায় (npm install-এর মতো)
```

যা যা এখন পর্যন্ত install করা: `flask`, `jupyterlab` (venv-এর ভেতরে)
