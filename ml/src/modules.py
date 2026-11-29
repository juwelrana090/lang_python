# ═══════════════════════════════════════════════════════════════
# 📦 modules.py — Python-এর ready-made যন্ত্রপাতি (module গুলো)
#
# চালানোর নিয়ম:
#   source .venv/bin/activate
#   python ml/src/modules.py
# বাংলা output Terminal-এ ভাঙা দেখালে — F5 (Debug Console) দিয়ে
# চালাও বা Mac-এর Terminal.app থেকে চালাও, ওখানে বাংলা নিখুঁত।
#
# মোট কথা: JS-এ আমরা লিখি    const fs = require("fs")
# Python-এ লিখি               import os
# কেন import? সব জিনিস নিজে বানাতে হয় না — অন্যের বানানো যন্ত্র
# ধার করলেই কাজ শেষ। নিচের os, json, pathlib, datetime সব
# Python-এর সাথে FREE আসে (npm-এর মতো, কিন্তু install লাগে না)।
# শুধু dotenv ব্যতিক্রম — ওটা pip দিয়ে install করতে হয়।
# ═══════════════════════════════════════════════════════════════

import os                              # JS: fs (ফাইল) + process (env, cwd)
import json                            # JS: JSON.stringify / JSON.parse
from pathlib import Path               # JS: path module-এর object-ওয়ালা ভার্সন
from datetime import datetime          # JS: new Date()

# কেন import সব উপরে? ফাইল শুরুতেই সব যন্ত্র এনে সাজিয়ে রাখাই নিয়ম —
# JS-এ যেমন সব require/import ফাইলের উপরে থাকে, Python-এও তাই।

# আমাদের খেলার ফোল্ডার — সব ফাইল এখানে বানাব, শেষে নিজেই মুছে ফেলব।
# __file__ = এই modules.py ফাইলটার নিজের রাস্তা (JS-এর __dirname-এর আত্মীয়)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEMO_DIR = os.path.join(BASE_DIR, "demo_storage")


# ─────────────────────────────────────────────────────────────
print("১. os — ফোল্ডার, ফাইল, environment")
print("=" * 60)

# JS: process.cwd() — script-টা এই মুহূর্তে কোন ফোল্ডার থেকে চলছে
cwd = os.getcwd()
print(f"os.getcwd()                          → {cwd}")

# JS: fs.existsSync() — আছে কি না, bool (True/False) ফেরত দেয়
print(f"os.path.exists(DEMO_DIR) আগে         → {os.path.exists(DEMO_DIR)}")

# JS: fs.mkdirSync(dir, { recursive: true })
# কেন exist_ok=True? স্ক্রিপ্ট দ্বিতীয়বার চালালে folder আগেই আছে —
# তখন error না খেয়ে চুপ করে থাকে। recursive: true-ও এই একই কাজ করে।
os.makedirs(DEMO_DIR, exist_ok=True)
print("os.makedirs(DEMO_DIR, exist_ok=True) → ফোল্ডার বানানো হলো")
print(f"os.path.exists(DEMO_DIR) পরে         → {os.path.exists(DEMO_DIR)}")

# JS: process.env.HOME — machine-এর environment variable পড়া
print(f"os.environ.get('HOME')               → {os.environ.get('HOME', '?')}")

# .get(key, default) = JS-এর process.env.X ?? "default" —
# key না থাকলে error না, বরং আমরা যে default দিলাম সেটাই ফেরত দেয়।
missing = os.environ.get("MY_API_KEY", "দেওয়া নেই")
print(f"os.environ.get('MY_API_KEY', ...)    → {missing}")
print()


# ─────────────────────────────────────────────────────────────
print("২. pathlib — রাস্তা (path) নিয়ে কাজ")
print("=" * 60)

# JS-এ path হলো একটা string ("/data/train.jsonl"), আর ভাঙতে হয়
# path.basename() ইত্যাদি function দিয়ে। Python-এ Path() দিলে ওটা
# একটা OBJECT হয়ে যায় — নিজের ভেতরেই .name, .parent তথ্য বহন করে।
p = Path("data/train.jsonl")            # ML-এ dataset ফাইলের ঠিক এমন রাস্তাই লাগে
print(f"Path('data/train.jsonl').name        → {p.name}")    # path.basename() → "train.jsonl"
print(f".stem                                → {p.stem}")     # নাম থেকে extension বাদ → "train"
print(f".suffix                              → {p.suffix}")   # path.extname() → ".jsonl"
print(f".parent                              → {p.parent}")   # path.dirname() → "data"

# pathlib-এর মজা: os.path.join(a, b)-এর বদলে a / b লেখা যায়!
joined = Path("ml") / "notes" / "phase1-notes.md"
print(f"Path('ml') / 'notes' / '...'         → {joined}")

# glob: একটা pattern দিয়ে অনেক ফাইল খুঁজে আনা
# JS: fs.readdirSync(folder).filter(f => f.endsWith(".py"))
# কেন দরকার? "folder-এর সব .csv dataset দাও" — ML-এ রোজকার কাজ।
py_files = sorted(Path(__file__).parent.glob("*.py"))
print(f"glob('*.py') — এই ফোল্ডারে .py ফাইল {len(py_files)}টা:")
for f in py_files:
    print(f"   • {f.name}")
print()


# ─────────────────────────────────────────────────────────────
print("৩. json — Python dict ⇄ JSON লেখা")
print("=" * 60)

# ML config — model train করার সেটিংস এমন dict-এই থাকে
config = {"model": "llama3", "epochs": 3, "lr": 0.0002}

# JS: JSON.stringify(config, null, 2) — dict → সুন্দর করা string
text = json.dumps(config, indent=2)
print("json.dumps(config, indent=2) →")
print(text)

# JS: JSON.parse(text) — string → ফেরত আসে dict
parsed = json.loads(text)
print(f"json.loads(...)['model']             → {parsed['model']}")

# ফাইলে লিখি — JS: fs.writeFileSync(path, text)
# কেন with? কাজ শেষ হলে ফাইলটা নিজে থেকেই বন্ধ হয়ে যায় (auto-close),
# ভুলে গেলেও ফাইল corrupt হয় না।
# dump আর dumps-এর পার্থক্য মনে রাখার সহজ উপায়: s = STRING —
#   dumps = string বানায়, dump = সরাসরি ফাইলে লেখে।
config_path = os.path.join(DEMO_DIR, "config.json")
with open(config_path, "w") as f:
    json.dump(config, f, indent=2)
print("json.dump(config, f, indent=2)       → লেখা হলো: demo_storage/config.json")

# ফোল্ডারে এখন কী ঢুকল? JS: fs.readdirSync()
print(f"os.listdir(DEMO_DIR)                 → {os.listdir(DEMO_DIR)}")

# ফাইল থেকে ফেরত পড়ি — JS: JSON.parse(fs.readFileSync(path, "utf8"))
with open(config_path) as f:
    loaded = json.load(f)
print(f"json.load(f)                         → {loaded} (type: {type(loaded).__name__})")

# কাজ শেষ — নিজের আবর্জনা নিজে পরিষ্কার করা (ভালো প্রোগ্রামারের অভ্যাস!)
os.remove(config_path)      # JS: fs.unlinkSync() — ফাইলটা মুছলাম
os.rmdir(DEMO_DIR)          # JS: fs.rmdirSync() — খালি ফোল্ডারটা মুছলাম
print("os.remove + os.rmdir                 → demo_storage সাফ, ঘর গোছানো!")
print()


# ─────────────────────────────────────────────────────────────
print("৪. datetime — সময় নিয়ে কাজ")
print("=" * 60)

# JS: new Date() — এখনকার মুহূর্তটা ধরা
now = datetime.now()
print(f"datetime.now()                       → {now}")

# strftime = "string from time" → JS: dayjs().format("DD-MM-YYYY HH:mm")
print(f".strftime('%d-%m-%Y %H:%M')          → {now.strftime('%d-%m-%Y %H:%M')}")

# isoformat → JS: date.toISOString() — সব machine-এ একই ফরম্যাট,
# তাই log আর data-র জন্য বিশ্বস্ত ফরম্যাট
print(f".isoformat()                         → {now.isoformat()}")

# কেন দরকার? ML-এ প্রতিটা experiment-এর পাশে "কখন হলো" লিখে রাখা
# জরুরি, আর timestamp দিয়ে ফাইলের নাম বানালে পুরনো result মুছে যায় না।
stamp = now.strftime("%Y-%m-%d_%H-%M")
print(f"ফাইলের নামের প্যাটার্ন                → result_{stamp}.json")
print()


# ─────────────────────────────────────────────────────────────
print("৫. dotenv — .env ফাইল থেকে secret key পড়া")
print("=" * 60)

# JS-এ: require("dotenv").config() — একই জিনিস, একই নামের package
# কেন .env? API key কোডের ভেতরে হার্ডকোড করলে git push-এর সাথে সাথে
# পৃথিবীকে দেখিয়ে দিলে! তাই key রাখা হয় আলাদা .env ফাইলে, আর
# .gitignore-এ ".env" লেখা থাকে যাতে git ওটাকে ছুঁয়েও না দেখে।
#
# এই package তোমার venv-এ না-ও থাকতে পারে — তাই try/except দিয়ে ঘিরে
# রাখা হলো: না থাকলে পুরো script crash করবে না, শুধু এই অংশ স্কিপ হবে।
# (আগের ফাইলে ঠিক এই কারণেই error আসতো!)
try:
    from dotenv import load_dotenv      # JS: require("dotenv")
    load_dotenv()                       # .env ফাইল পড়ে os.environ-এ ঢেলে দেয়
    found = bool(os.environ.get("ANTHROPIC_API_KEY"))
    # ⚠️ key-এর আসল value print করছি না — secret print করা নিরাপদ না!
    print(f"load_dotenv() → key পাওয়া গেছে কি না    → {found}")
except ImportError:
    print("⚠️  python-dotenv install নেই। চাইলে চালাও:")
    print("       pip install python-dotenv")
    print("   তারপর আবার চালালে এই অংশটা কাজ করবে।")


print()
print("✅ ৫টা module-ই একবার করে চললো — কোনো error ছাড়াই!")
