# 🦙 লোকাল কোডিং মডেল সেটআপ গাইড (llama.cpp + Qwen Code + Claude Code)

> **লক্ষ্য:** `llama.cpp` দিয়ে লোকাল পিসিতে একাধিক কোডিং মডেল চালানো এবং সেগুলোকে **Qwen Code** ও **Claude Code**-এর সাথে কানেক্ট করা — PowerShell ও Bash দুটোতেই।
> **হার্ডওয়্যার:** Ryzen 9 9900X (12 core) · 32 GB RAM · RTX 3060 **12 GB VRAM** · Windows 11
> **llama.cpp বিল্ড:** `b12855` (আপনার লগ অনুযায়ী)

---

## 📑 সূচিপত্র

1. [আপনার সমস্যা কোথায় হয়েছিল (লগ বিশ্লেষণ)](#১-আপনার-সমস্যা-কোথায়-হয়েছিল)
2. [কনসেপ্ট: llama-cli বনাম llama-server](#২-কনসেপ্ট)
3. [PowerShell বনাম Bash — মাল্টি-লাইন কমান্ডের পার্থক্য](#৩-powershell-বনাম-bash)
4. [আপনার পিসিতে কোন মডেল চলবে](#৪-আপনার-পিসিতে-কোন-মডেল-চলবে)
5. [মডেল ডাউনলোড](#৫-মডেল-ডাউনলোড)
6. [সার্ভার চালু করা (প্রতিটি মডেলের কমান্ড)](#৬-সার্ভার-চালু-করা)
7. [সার্ভার ঠিক আছে কিনা টেস্ট](#৭-সার্ভার-টেস্ট)
8. [Qwen Code কানেক্ট করা](#৮-qwen-code-কানেক্ট-করা)
9. [Claude Code কানেক্ট করা](#৯-claude-code-কানেক্ট-করা)
10. [এক কমান্ডে মডেল বদল (হেল্পার স্ক্রিপ্ট)](#১০-হেল্পার-স্ক্রিপ্ট)
11. [ফ্ল্যাগ রেফারেন্স](#১১-ফ্ল্যাগ-রেফারেন্স)
12. [মনিটরিং](#১২-মনিটরিং)
13. [ট্রাবলশুটিং](#১৩-ট্রাবলশুটিং)
14. [মডেল ইনস্টল ও সম্পূর্ণ মুছে ফেলা (ডিস্ক ক্লিন)](#১৪-মডেল-ইনস্টল-ও-সম্পূর্ণ-মুছে-ফেলা)
15. [A–Z: Qwen3-Coder-30B + Claude Code Desktop](#১৫-az-qwen3-coder-30b--claude-code-desktop)

---

## ১. আপনার সমস্যা কোথায় হয়েছিল

আপনার টার্মিনাল লগে দুটি আলাদা ভুল ছিল:

| # | ভুল | কারণ | সমাধান |
|---|------|-------|---------|
| 1 | `error: invalid argument: \` | **PowerShell-এ `\` লাইন-কন্টিনিউশন নয়।** `\` আসলে Linux/Bash-এর নিয়ম। PowerShell `\`-কে সাধারণ আর্গুমেন্ট ধরে `llama-server`-এ পাঠিয়েছে। | PowerShell-এ **ব্যাকটিক (`` ` ``)** ব্যবহার করুন, অথবা পুরো কমান্ড **এক লাইনে** লিখুন। |
| 2 | `--host ...` লাইনে `Missing expression after unary operator '--'` | প্রথম লাইন `\`-এ আটকে যাওয়ায় পরের লাইনগুলো আলাদা কমান্ড হিসেবে চলেছে। | একই — এক লাইন বা ব্যাকটিক। |
| 3 | মডেল পাথ `./models/TwIL-8B.Q4_K_M.gguf` | আপনার ডাউনলোড হওয়া ফাইলের নাম আসলে `TwIL-LM2-Q4_K_M.gguf` এবং সেটা `./models/`-এ নেই, Hugging Face ক্যাশে আছে। | `-m` এর বদলে `-hf webAI-Official/TwIL-LM:Q4_K_M` ব্যবহার করুন। |

✅ **সঠিক কমান্ড (PowerShell, এক লাইনে):**

```powershell
llama-server -hf webAI-Official/TwIL-LM:Q4_K_M --host 127.0.0.1 --port 8080 -ngl 99 -c 8192 --jinja
```

---

## ২. কনসেপ্ট

| টুল | কাজ | কখন ব্যবহার করবেন |
|------|------|------------------|
| `llama-cli` | টার্মিনালে সরাসরি চ্যাট | মডেল কাজ করছে কিনা দ্রুত টেস্ট |
| `llama-server` | **লোকাল API সার্ভার** (OpenAI + Anthropic সামঞ্জস্যপূর্ণ) | **Qwen Code / Claude Code / Aider / Continue** — এজেন্টের জন্য এটাই লাগবে |

**কাজের ধারা:**

```
[ মডেল GGUF ]  →  [ llama-server :8080 ]  →  [ Qwen Code / Claude Code ]
   (GPU/RAM)         (API এন্ডপয়েন্ট)            (কোডিং এজেন্ট)
```

> ⚠️ `llama-cli` চালিয়ে রাখলে এজেন্ট কানেক্ট হবে না। এজেন্টের জন্য **`llama-server` আলাদা টার্মিনালে চালু রাখতে হবে**, আর এজেন্ট চলবে **অন্য টার্মিনালে**।

---

## ৩. PowerShell বনাম Bash

| বিষয় | PowerShell | Bash (Git Bash / WSL) |
|-------|-----------|------------------------|
| লাইন ভাঙা | `` ` `` (ব্যাকটিক, **শেষ অক্ষর** হতে হবে, পরে স্পেস নয়) | `\` |
| এনভায়রনমেন্ট ভ্যারিয়েবল সেট | `$env:NAME = "value"` | `export NAME="value"` |
| ভ্যারিয়েবল মুছা | `Remove-Item Env:NAME` | `unset NAME` |
| স্থায়ীভাবে সেট | `setx NAME "value"` (নতুন টার্মিনালে কার্যকর) | `~/.bashrc`-এ `export` লাইন |
| HTTP টেস্ট | `curl.exe` বা `Invoke-RestMethod` | `curl` |
| হোম ফোল্ডার | `$HOME` / `$env:USERPROFILE` | `~` |

> ⚠️ PowerShell-এ শুধু `curl` লিখলে সেটা `Invoke-WebRequest`-এর alias — তাই `curl.exe` লিখুন।

**একই কমান্ড, দুই ভাবে:**

```powershell
# PowerShell — ব্যাকটিক (`)
llama-server -hf webAI-Official/TwIL-LM:Q4_K_M `
  --host 127.0.0.1 `
  --port 8080 `
  -ngl 99 `
  -c 8192
```

```bash
# Bash — ব্যাকস্ল্যাশ (\)
llama-server -hf webAI-Official/TwIL-LM:Q4_K_M \
  --host 127.0.0.1 \
  --port 8080 \
  -ngl 99 \
  -c 8192
```

---

## ৪. আপনার পিসিতে কোন মডেল চলবে

### 🧮 হার্ডওয়্যার বিশ্লেষণ

| উপাদান | স্পেক | মডেলের জন্য অর্থ |
|---------|-------|-------------------|
| GPU | RTX 3060 **12 GB** | মডেলের ওজন + KV cache ~১১ GB-এর মধ্যে থাকলে পুরোটা GPU-তে, দ্রুত। |
| RAM | 32 GB (31.1 usable) | VRAM-এ না ধরলে বাকিটা RAM-এ। **MoE মডেল** এখানে দারুণ কাজ করে। |
| CPU | Ryzen 9 9900X, 12 core | CPU-তে অফলোড করা অংশও যথেষ্ট দ্রুত চলবে। |
| iGPU | AMD Radeon 486 MB | **ব্যবহারযোগ্য নয়** — উপেক্ষা করুন। |

**থাম্ব রুল:** Q4_K_M মডেলে ফাইল সাইজ ≈ প্যারামিটার (বিলিয়ন) × 0.6 GB। এর সাথে KV cache যোগ হবে।

### 📋 প্রস্তাবিত ৫টি কোডিং মডেল

| # | মডেল | ধরন | Q4_K_M সাইজ | কোথায় চলবে | গতি (আনুমানিক) | কেন নেবেন |
|---|--------|------|--------------|--------------|-----------------|------------|
| 1 | **Qwen3-Coder-30B-A3B-Instruct** | MoE (30B, active 3B) | ~18 GB | GPU + RAM মিশ্র (`--n-cpu-moe`) | মাঝারি-দ্রুত (২০–৪০ tok/s) | **এজেন্টিক কোডিং + টুল কলিংয়ের জন্য আপনার পিসিতে সেরা পছন্দ** |
| 2 | **Qwen2.5-Coder-14B-Instruct** | Dense | ~9 GB | পুরোটা GPU | দ্রুত | স্থিতিশীল, ভালো কোড জেনারেশন |
| 3 | **Qwen2.5-Coder-7B-Instruct** | Dense | ~4.7 GB | পুরোটা GPU | খুব দ্রুত | হালকা, বড় কনটেক্সট রাখা যায় |
| 4 | **gpt-oss-20b** | MoE (21B, active 3.6B) | ~12 GB (MXFP4) | GPU + RAM মিশ্র | দ্রুত | রিজনিং ভালো, টুল কলিং সাপোর্ট |
| 5 | **Devstral-Small (24B)** | Dense | ~14 GB | আংশিক GPU, বাকি RAM | ধীর (৮–১৫ tok/s) | এজেন্টিক SWE টাস্কে তৈরি, কোডবেস এডিটিং |

> **অতিরিক্ত বিকল্প:** `DeepSeek-Coder-V2-Lite-Instruct` (16B MoE), `Qwen3-14B`, আপনার ইতিমধ্যে ডাউনলোড করা `TwIL-LM`।

### ❌ যা চালাতে যাবেন না

- **৭০B+ ডেন্স মডেল** (Llama-70B ইত্যাদি) — মেমরিতে ধরবে না বা ১–২ tok/s হবে।
- **Qwen3-Coder-480B, DeepSeek-V3/R1 (৬৭১B)** — অসম্ভব।
- **Q8 / F16** — ১৪B+ মডেলে VRAM ফুরাবে। **Q4_K_M** দিয়েই শুরু করুন।

> 📝 **সতর্কতা:** মডেলের রিপোজিটরি নাম ও সাইজ সময়ের সাথে বদলায়। ডাউনলোডের আগে [huggingface.co](https://huggingface.co) এ নাম লিখে সার্চ করে ফাইলের সাইজ দেখে নিন।

---

## ৫. মডেল ডাউনলোড

### পদ্ধতি ১ — `-hf` (সবচেয়ে সহজ)

`llama-server` নিজেই প্রথমবার ডাউনলোড করে ক্যাশে রাখে। আপনার পিসিতে ক্যাশ ফোল্ডার: `C:\Users\<আপনি>\.cache\huggingface\hub\` (প্রতিটি মডেল `models--<org>--<repo>` নামের আলাদা ফোল্ডারে)। পরের বার আর ডাউনলোড হয় না।

```
-hf <রিপো>:<কোয়ান্ট>
```

| মডেল | `-hf` মান (রিপো নাম যাচাই করে নিন) |
|-------|-----------------------------------|
| Qwen3-Coder-30B-A3B | `unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M` |
| Qwen2.5-Coder-14B | `bartowski/Qwen2.5-Coder-14B-Instruct-GGUF:Q4_K_M` |
| Qwen2.5-Coder-7B | `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M` |
| gpt-oss-20b | `ggml-org/gpt-oss-20b-GGUF` |
| Devstral-Small | `unsloth/Devstral-Small-2507-GGUF:Q4_K_M` |

### পদ্ধতি ২ — `huggingface-cli` (নির্দিষ্ট ফোল্ডারে)

```powershell
# একবার ইনস্টল
pip install -U "huggingface_hub[cli]"

# PowerShell
hf download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF `
  --include "*q4_k_m*.gguf" `
  --local-dir C:\models\qwen2.5-coder-7b
```

```bash
# Bash
hf download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF \
  --include "*q4_k_m*.gguf" \
  --local-dir /c/models/qwen2.5-coder-7b
```

> `huggingface-cli` পুরনো নাম, নতুন ভার্সনে `hf`। কোনটা কাজ করে দেখে নিন।
> 📁 **পরামর্শ:** মডেল রাখার জন্য `C:\models\` ফোল্ডার বানান। আপনার ডিস্ক প্রায় ভর্তি (১.৯০ TB / ২.৩০ TB) — প্রতিটি মডেল ৫–২০ GB, তাই ৫টি মিলে ~৬০ GB লাগবে।

### ক্যাশ দেখা ও পরিষ্কার

```powershell
llama-server --cache-list                       # ক্যাশে কী আছে
Get-ChildItem C:\models -Recurse -Filter *.gguf | Select Name, @{n='GB';e={[math]::Round($_.Length/1GB,2)}}
```

---

## ৬. সার্ভার চালু করা

### ⚙️ সব মডেলের জন্য সাধারণ নিয়ম (এজেন্টের জন্য জরুরি)

| ফ্ল্যাগ | কেন লাগবে |
|---------|-----------|
| `-ngl 99` | সব লেয়ার GPU-তে পাঠানোর চেষ্টা |
| `-c 32768` | **Claude Code / Qwen Code-এর সিস্টেম প্রম্পট ও টুল ডেফিনিশনেই ১৫–২০ হাজার টোকেন লাগে।** ৮১৯২ হলে এজেন্ট লুপে আটকাবে বা ফাঁকা উত্তর দেবে। |
| `-np 1` | **এক স্লট।** নইলে কনটেক্সট একাধিক স্লটে ভাগ হয়ে প্রতিটির ভাগে কমে যায়। |
| `--jinja` | টুল কলিংয়ের জন্য চ্যাট টেমপ্লেট সক্রিয় (নতুন বিল্ডে ডিফল্ট, তবু দিন) |
| `-fa on` | Flash Attention — KV cache মেমরি কম, গতি বেশি |
| `-ctk q8_0 -ctv q8_0` | KV cache অর্ধেক সাইজে — লম্বা কনটেক্সট VRAM-এ ধরে |
| `--alias <নাম>` | এজেন্টে মডেলের সহজ নাম |
| `--host 127.0.0.1` | শুধু আপনার পিসি থেকে অ্যাক্সেস (নিরাপদ) |

> 🔒 `--host 0.0.0.0` দেবেন না, যদি না নেটওয়ার্কের অন্য ডিভাইসে দরকার হয়। এতে সার্ভার LAN-এ উন্মুক্ত হয়।

---

### মডেল 1 — Qwen3-Coder-30B-A3B (⭐ প্রধান পছন্দ)

MoE মডেলে সব এক্সপার্ট VRAM-এ ধরে না। **এটেনশন লেয়ার GPU-তে, কিছু এক্সপার্ট CPU/RAM-এ** রাখলে দ্রুত চলে। `--n-cpu-moe N` = প্রথম N লেয়ারের এক্সপার্ট CPU-তে।

**PowerShell:**

```powershell
llama-server `
  -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M `
  --alias qwen3-coder `
  --host 127.0.0.1 --port 8080 `
  -ngl 99 --n-cpu-moe 30 `
  -c 32768 -np 1 `
  -fa on -ctk q8_0 -ctv q8_0 `
  --jinja
```

**Bash:**

```bash
llama-server \
  -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M \
  --alias qwen3-coder \
  --host 127.0.0.1 --port 8080 \
  -ngl 99 --n-cpu-moe 30 \
  -c 32768 -np 1 \
  -fa on -ctk q8_0 -ctv q8_0 \
  --jinja
```

**টিউনিং (গুরুত্বপূর্ণ):**

- `--n-cpu-moe 30` নিরাপদ শুরুর মান। `nvidia-smi`-তে VRAM ~১১ GB-এর নিচে থাকলে মান **কমান** (যেমন 24 → 20) — যত কম, তত বেশি GPU-তে, তত দ্রুত।
- `CUDA out of memory` এলে মান **বাড়ান** (যেমন 36) অথবা `-c` কমান।
- সব এক্সপার্ট RAM-এ রাখতে চাইলে (সবচেয়ে নিরাপদ): `--n-cpu-moe 99`।

---

### মডেল 2 — Qwen2.5-Coder-14B (পুরোটা GPU-তে)

```powershell
llama-server `
  -hf bartowski/Qwen2.5-Coder-14B-Instruct-GGUF:Q4_K_M `
  --alias qwen-coder-14b `
  --host 127.0.0.1 --port 8080 `
  -ngl 99 -c 24576 -np 1 `
  -fa on -ctk q8_0 -ctv q8_0 `
  --jinja
```

```bash
llama-server \
  -hf bartowski/Qwen2.5-Coder-14B-Instruct-GGUF:Q4_K_M \
  --alias qwen-coder-14b \
  --host 127.0.0.1 --port 8080 \
  -ngl 99 -c 24576 -np 1 \
  -fa on -ctk q8_0 -ctv q8_0 \
  --jinja
```

> মডেল ~9 GB + KV cache — `-c 24576` পর্যন্ত 12 GB-এ নিরাপদ। OOM হলে `-c 16384` করুন।

---

### মডেল 3 — Qwen2.5-Coder-7B (হালকা ও দ্রুত)

```powershell
llama-server `
  -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M `
  --alias qwen-coder-7b `
  --host 127.0.0.1 --port 8080 `
  -ngl 99 -c 65536 -np 1 `
  -fa on -ctk q8_0 -ctv q8_0 `
  --jinja
```

```bash
llama-server \
  -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M \
  --alias qwen-coder-7b \
  --host 127.0.0.1 --port 8080 \
  -ngl 99 -c 65536 -np 1 \
  -fa on -ctk q8_0 -ctv q8_0 \
  --jinja
```

---

### মডেল 4 — gpt-oss-20b

```powershell
llama-server `
  -hf ggml-org/gpt-oss-20b-GGUF `
  --alias gpt-oss-20b `
  --host 127.0.0.1 --port 8080 `
  -ngl 99 --n-cpu-moe 8 `
  -c 32768 -np 1 `
  -fa on --jinja
```

```bash
llama-server \
  -hf ggml-org/gpt-oss-20b-GGUF \
  --alias gpt-oss-20b \
  --host 127.0.0.1 --port 8080 \
  -ngl 99 --n-cpu-moe 8 \
  -c 32768 -np 1 \
  -fa on --jinja
```

---

### মডেল 5 — Devstral-Small (24B, আংশিক অফলোড)

Dense মডেল, তাই `--n-cpu-moe` নয়; `-ngl` কমিয়ে লেয়ার ভাগ করতে হয়।

```powershell
llama-server `
  -hf unsloth/Devstral-Small-2507-GGUF:Q4_K_M `
  --alias devstral `
  --host 127.0.0.1 --port 8080 `
  -ngl 30 -c 16384 -np 1 `
  -fa on -ctk q8_0 -ctv q8_0 `
  --jinja
```

```bash
llama-server \
  -hf unsloth/Devstral-Small-2507-GGUF:Q4_K_M \
  --alias devstral \
  --host 127.0.0.1 --port 8080 \
  -ngl 30 -c 16384 -np 1 \
  -fa on -ctk q8_0 -ctv q8_0 \
  --jinja
```

> `-ngl 30` থেকে শুরু করুন। VRAM বাকি থাকলে বাড়ান (32, 34…), OOM হলে কমান।

---

### 🔁 একাধিক মডেল — কীভাবে ভাবতে হবে

আপনার 12 GB VRAM-এ **একসাথে একটি বড় মডেলই** চলে। তাই:

- ✅ **একবারে একটি মডেল** চালান; বদলাতে চাইলে `Ctrl+C` দিয়ে সার্ভার বন্ধ করে অন্যটি চালু করুন (দেখুন [হেল্পার স্ক্রিপ্ট](#১০-হেল্পার-স্ক্রিপ্ট))।
- ⚠️ দুটি সার্ভার দুই পোর্টে (8080, 8081) একসাথে চালালে VRAM ভাগ হবে — শুধু ছোট মডেল (৭B) + `-ngl 0` (CPU) কম্বিনেশনে সম্ভব।

---

## ৭. সার্ভার টেস্ট

সার্ভার চালু থাকা অবস্থায় **নতুন টার্মিনাল** খুলুন।

**PowerShell:**

```powershell
# স্বাস্থ্য পরীক্ষা — {"status":"ok"} আসতে হবে
curl.exe http://127.0.0.1:8080/health

# মডেল তালিকা
curl.exe http://127.0.0.1:8080/v1/models

# একটি প্রশ্ন (OpenAI ফরম্যাট)
$body = @{
  model    = "qwen3-coder"
  messages = @(@{ role = "user"; content = "Python-এ fibonacci ফাংশন লিখো" })
} | ConvertTo-Json -Depth 5
Invoke-RestMethod -Uri http://127.0.0.1:8080/v1/chat/completions `
  -Method Post -ContentType "application/json" -Body $body
```

**Bash:**

```bash
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/v1/models

curl http://127.0.0.1:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-coder","messages":[{"role":"user","content":"Python-এ fibonacci ফাংশন লিখো"}]}'
```

> 🌐 ব্রাউজারে `http://127.0.0.1:8080` খুললে llama.cpp-এর বিল্ট-ইন Web UI-তে সরাসরি চ্যাট করা যায়।

---

## ৮. Qwen Code কানেক্ট করা

Qwen Code একটি টার্মিনাল-ভিত্তিক কোডিং এজেন্ট, যা OpenAI-সামঞ্জস্যপূর্ণ API-তে কাজ করে।

### ধাপ ১ — ইনস্টল (Node.js 20+ লাগবে)

```powershell
node --version                         # v20 বা তার বেশি হতে হবে
npm install -g @qwen-code/qwen-code
qwen --version
```

### ধাপ ২ — এনভায়রনমেন্ট ভ্যারিয়েবল সেট

**PowerShell (বর্তমান সেশনের জন্য):**

```powershell
$env:OPENAI_BASE_URL = "http://127.0.0.1:8080/v1"
$env:OPENAI_API_KEY  = "local"
$env:OPENAI_MODEL    = "qwen3-coder"
```

**Bash:**

```bash
export OPENAI_BASE_URL="http://127.0.0.1:8080/v1"
export OPENAI_API_KEY="local"
export OPENAI_MODEL="qwen3-coder"
```

> `OPENAI_MODEL`-এর মান হবে সার্ভারের `--alias` যা দিয়েছেন তা। API key যেকোনো টেক্সট হলেই চলবে (লোকাল সার্ভারে যাচাই হয় না), তবে ফাঁকা রাখবেন না।

### ধাপ ৩ — চালান

```powershell
cd C:\Dev\Python\আপনার-প্রজেক্ট
qwen
```

### স্থায়ী কনফিগারেশন (প্রতিবার সেট করতে না চাইলে)

প্রজেক্ট ফোল্ডারে `.env` ফাইল তৈরি করুন:

```ini
OPENAI_BASE_URL=http://127.0.0.1:8080/v1
OPENAI_API_KEY=local
OPENAI_MODEL=qwen3-coder
```

> ⚠️ কনফিগারেশনের ফরম্যাট ভার্সন ভেদে বদলাতে পারে। না চললে `qwen --help` ও অফিসিয়াল ডকুমেন্টেশন দেখুন।

---

## ৯. Claude Code কানেক্ট করা

নতুন `llama-server` **Anthropic Messages API (`/v1/messages`)** সাপোর্ট করে, তাই Claude Code-কে সরাসরি লোকাল সার্ভারে পয়েন্ট করা যায়। এজন্য কোনো Anthropic অ্যাকাউন্ট বা ইন্টারনেট ছাড়াই চলে।

### ধাপ ১ — Claude Code ইনস্টল

```powershell
# PowerShell
irm https://claude.ai/install.ps1 | iex
# অথবা npm দিয়ে:
npm install -g @anthropic-ai/claude-code
claude --version
```

```bash
# Bash
npm install -g @anthropic-ai/claude-code
```

### ধাপ ২ — এনভায়রনমেন্ট ভ্যারিয়েবল

**PowerShell:**

```powershell
$env:ANTHROPIC_BASE_URL   = "http://127.0.0.1:8080"
$env:ANTHROPIC_AUTH_TOKEN = "local"
$env:ANTHROPIC_API_KEY    = ""
$env:ANTHROPIC_MODEL      = "qwen3-coder"
$env:ANTHROPIC_DEFAULT_SONNET_MODEL = "qwen3-coder"
$env:ANTHROPIC_DEFAULT_HAIKU_MODEL  = "qwen3-coder"
$env:ANTHROPIC_DEFAULT_OPUS_MODEL   = "qwen3-coder"
$env:CLAUDE_CODE_ATTRIBUTION_HEADER = "0"
$env:CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC = "1"
```

**Bash:**

```bash
export ANTHROPIC_BASE_URL="http://127.0.0.1:8080"
export ANTHROPIC_AUTH_TOKEN="local"
export ANTHROPIC_API_KEY=""
export ANTHROPIC_MODEL="qwen3-coder"
export ANTHROPIC_DEFAULT_SONNET_MODEL="qwen3-coder"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="qwen3-coder"
export ANTHROPIC_DEFAULT_OPUS_MODEL="qwen3-coder"
export CLAUDE_CODE_ATTRIBUTION_HEADER="0"
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1"
```

| ভ্যারিয়েবল | কাজ |
|-------------|------|
| `ANTHROPIC_BASE_URL` | Claude Code-কে লোকাল সার্ভারে পাঠায় (**শেষে `/v1` দেবেন না**) |
| `ANTHROPIC_AUTH_TOKEN` | যেকোনো ডামি মান |
| `ANTHROPIC_MODEL` + `DEFAULT_*_MODEL` | Sonnet/Haiku/Opus যেটাই চাক, সার্ভারের `--alias` নামে যাবে (নইলে ব্যাকগ্রাউন্ড টাস্ক অজানা মডেলনাম পাঠিয়ে ফেইল করে) |
| `CLAUDE_CODE_ATTRIBUTION_HEADER=0` | প্রতি রিকোয়েস্টে বদলানো হেডার বন্ধ → llama.cpp-এর প্রম্পট ক্যাশ কাজ করে, **অনেক দ্রুত হয়** |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` | অপ্রয়োজনীয় নেটওয়ার্ক কল বন্ধ |

### ধাপ ৩ — চালান

```powershell
cd C:\Dev\Python\আপনার-প্রজেক্ট
claude
```

### ⚠️ বাস্তবসম্মত প্রত্যাশা

- লোকাল ৭B–৩০B মডেল ক্লাউডের Claude-এর মতো নির্ভুল **নয়**। ছোট টাস্ক (ফাংশন লেখা, বাগ ফিক্স, ফাইল এডিট) ভালো চলে; বড় রিফ্যাক্টরে ভুল হতে পারে।
- প্রথম রিকোয়েস্ট ধীর (বড় সিস্টেম প্রম্পট প্রসেস হয়)। পরের গুলো ক্যাশের কারণে দ্রুত।
- আপনার আসল Claude সাবস্ক্রিপশনে ফিরতে চাইলে ভ্যারিয়েবলগুলো মুছুন (নিচে)।

### 🔙 লোকাল মোড বন্ধ করে আসল Claude-এ ফেরা

```powershell
# PowerShell
Remove-Item Env:ANTHROPIC_BASE_URL, Env:ANTHROPIC_AUTH_TOKEN, Env:ANTHROPIC_MODEL, `
  Env:ANTHROPIC_DEFAULT_SONNET_MODEL, Env:ANTHROPIC_DEFAULT_HAIKU_MODEL, Env:ANTHROPIC_DEFAULT_OPUS_MODEL -ErrorAction SilentlyContinue
```

```bash
# Bash
unset ANTHROPIC_BASE_URL ANTHROPIC_AUTH_TOKEN ANTHROPIC_MODEL \
  ANTHROPIC_DEFAULT_SONNET_MODEL ANTHROPIC_DEFAULT_HAIKU_MODEL ANTHROPIC_DEFAULT_OPUS_MODEL
```

> 💡 **টিপস:** পুরো পিসির জন্য `setx` দিয়ে স্থায়ী না করে, নিচের হেল্পার ফাংশন ব্যবহার করুন — যাতে শুধু প্রয়োজনের সময় লোকাল মোড চালু হয়।

---

## ১০. হেল্পার স্ক্রিপ্ট

প্রতিবার লম্বা কমান্ড টাইপ না করতে এক নাম-এ সব সেট করুন।

### PowerShell — `$PROFILE`-এ যোগ করুন

```powershell
notepad $PROFILE      # ফাইল না থাকলে: New-Item -Force -Path $PROFILE
```

নিচের কোড পেস্ট করে সেভ করুন, তারপর নতুন টার্মিনাল খুলুন:

```powershell
# ===== লোকাল LLM হেল্পার =====
function Start-Llm {
  param(
    [ValidateSet("qwen3-coder","qwen-14b","qwen-7b","gpt-oss","devstral")]
    [string]$Model = "qwen3-coder"
  )
  $common = @("--host","127.0.0.1","--port","8080","-np","1","-fa","on","--jinja")
  switch ($Model) {
    "qwen3-coder" { llama-server -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M --alias qwen3-coder -ngl 99 --n-cpu-moe 30 -c 32768 -ctk q8_0 -ctv q8_0 @common }
    "qwen-14b"    { llama-server -hf bartowski/Qwen2.5-Coder-14B-Instruct-GGUF:Q4_K_M --alias qwen-coder-14b -ngl 99 -c 24576 -ctk q8_0 -ctv q8_0 @common }
    "qwen-7b"     { llama-server -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M --alias qwen-coder-7b -ngl 99 -c 65536 -ctk q8_0 -ctv q8_0 @common }
    "gpt-oss"     { llama-server -hf ggml-org/gpt-oss-20b-GGUF --alias gpt-oss-20b -ngl 99 --n-cpu-moe 8 -c 32768 @common }
    "devstral"    { llama-server -hf unsloth/Devstral-Small-2507-GGUF:Q4_K_M --alias devstral -ngl 30 -c 16384 -ctk q8_0 -ctv q8_0 @common }
  }
}

function Use-LocalClaude {
  param([string]$Alias = "qwen3-coder")
  $env:ANTHROPIC_BASE_URL   = "http://127.0.0.1:8080"
  $env:ANTHROPIC_AUTH_TOKEN = "local"
  $env:ANTHROPIC_API_KEY    = ""
  $env:ANTHROPIC_MODEL = $Alias
  $env:ANTHROPIC_DEFAULT_SONNET_MODEL = $Alias
  $env:ANTHROPIC_DEFAULT_HAIKU_MODEL  = $Alias
  $env:ANTHROPIC_DEFAULT_OPUS_MODEL   = $Alias
  $env:CLAUDE_CODE_ATTRIBUTION_HEADER = "0"
  $env:CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC = "1"
  Write-Host "Claude Code -> লোকাল ($Alias)" -ForegroundColor Green
}

function Use-LocalQwen {
  param([string]$Alias = "qwen3-coder")
  $env:OPENAI_BASE_URL = "http://127.0.0.1:8080/v1"
  $env:OPENAI_API_KEY  = "local"
  $env:OPENAI_MODEL    = $Alias
  Write-Host "Qwen Code -> লোকাল ($Alias)" -ForegroundColor Green
}
```

**ব্যবহার:**

```powershell
# টার্মিনাল ১ — সার্ভার
Start-Llm qwen3-coder

# টার্মিনাল ২ — এজেন্ট
cd C:\Dev\Python\my-project
Use-LocalClaude qwen3-coder
claude
# অথবা
Use-LocalQwen qwen3-coder
qwen
```

### Bash — `~/.bashrc`-এ যোগ করুন

```bash
# ===== লোকাল LLM হেল্পার =====
start_llm() {
  local common=(--host 127.0.0.1 --port 8080 -np 1 -fa on --jinja)
  case "${1:-qwen3-coder}" in
    qwen3-coder) llama-server -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M --alias qwen3-coder -ngl 99 --n-cpu-moe 30 -c 32768 -ctk q8_0 -ctv q8_0 "${common[@]}" ;;
    qwen-14b)    llama-server -hf bartowski/Qwen2.5-Coder-14B-Instruct-GGUF:Q4_K_M --alias qwen-coder-14b -ngl 99 -c 24576 -ctk q8_0 -ctv q8_0 "${common[@]}" ;;
    qwen-7b)     llama-server -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M --alias qwen-coder-7b -ngl 99 -c 65536 -ctk q8_0 -ctv q8_0 "${common[@]}" ;;
    gpt-oss)     llama-server -hf ggml-org/gpt-oss-20b-GGUF --alias gpt-oss-20b -ngl 99 --n-cpu-moe 8 -c 32768 "${common[@]}" ;;
    devstral)    llama-server -hf unsloth/Devstral-Small-2507-GGUF:Q4_K_M --alias devstral -ngl 30 -c 16384 -ctk q8_0 -ctv q8_0 "${common[@]}" ;;
    *) echo "ব্যবহার: start_llm {qwen3-coder|qwen-14b|qwen-7b|gpt-oss|devstral}" ;;
  esac
}

use_local_claude() {
  local alias="${1:-qwen3-coder}"
  export ANTHROPIC_BASE_URL="http://127.0.0.1:8080"
  export ANTHROPIC_AUTH_TOKEN="local"
  export ANTHROPIC_API_KEY=""
  export ANTHROPIC_MODEL="$alias"
  export ANTHROPIC_DEFAULT_SONNET_MODEL="$alias"
  export ANTHROPIC_DEFAULT_HAIKU_MODEL="$alias"
  export ANTHROPIC_DEFAULT_OPUS_MODEL="$alias"
  export CLAUDE_CODE_ATTRIBUTION_HEADER="0"
  export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1"
  echo "Claude Code -> লোকাল ($alias)"
}

use_local_qwen() {
  local alias="${1:-qwen3-coder}"
  export OPENAI_BASE_URL="http://127.0.0.1:8080/v1"
  export OPENAI_API_KEY="local"
  export OPENAI_MODEL="$alias"
  echo "Qwen Code -> লোকাল ($alias)"
}
```

```bash
source ~/.bashrc
start_llm qwen3-coder          # টার্মিনাল ১
use_local_claude qwen3-coder && claude   # টার্মিনাল ২
```

> ⚠️ মডেল বদলালে **দুটো জায়গাতেই** একই alias দিন: (১) সার্ভারে `--alias`, (২) এজেন্টে `Use-LocalClaude <alias>`।

---

## ১১. ফ্ল্যাগ রেফারেন্স

| ফ্ল্যাগ | কাজ | বাংলা উদাহরণ |
|---------|------|---------------|
| `-m <ফাইল>` | লোকাল GGUF ফাইল থেকে লোড | `-m C:\models\qwen.gguf` |
| `-hf <repo>:<quant>` | Hugging Face থেকে ডাউনলোড+লোড | `-hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M` |
| `--alias <নাম>` | API-তে মডেলের নাম | `--alias qwen3-coder` |
| `--host` / `--port` | সার্ভারের ঠিকানা | `--host 127.0.0.1 --port 8080` |
| `-ngl N` | N-টি লেয়ার GPU-তে (`99` = সব) | VRAM কম হলে `-ngl 30` |
| `--n-cpu-moe N` | MoE মডেলের প্রথম N লেয়ারের এক্সপার্ট CPU-তে | `--n-cpu-moe 30` |
| `-c N` | কনটেক্সট সাইজ (টোকেন) | এজেন্টের জন্য ≥ `32768` |
| `-np N` | সমান্তরাল স্লট | `-np 1` (একজন ইউজার) |
| `-fa on` | Flash Attention | মেমরি বাঁচায় |
| `-ctk / -ctv q8_0` | KV cache কোয়ান্টাইজ | VRAM ~৫০% সাশ্রয় |
| `-t N` | CPU থ্রেড | `-t 12` (আপনার ১২ কোর) |
| `--jinja` | টুল কলিং-এর চ্যাট টেমপ্লেট | এজেন্টে **আবশ্যক** |
| `--mlock` | মডেল RAM-এ লক করে | লেটেন্সি স্পাইক কমে |
| `-b N` / `-ub N` | ব্যাচ / মাইক্রো-ব্যাচ সাইজ | কমালে মেমরি কম |
| `--cache-list` | ডাউনলোড করা মডেল দেখায় | |
| `--list-devices` | GPU/CPU ডিভাইস দেখায় | RTX 3060 আছে কিনা যাচাই |
| `--version` | ভার্সন | |

---

## ১২. মনিটরিং

```powershell
# GPU — প্রতি ২ সেকেন্ডে রিফ্রেশ (VRAM কত গেছে দেখুন)
nvidia-smi -l 2

# শুধু দরকারি তথ্য
nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv -l 2

# সিস্টেম RAM
Get-CimInstance Win32_OperatingSystem | Select @{n='FreeGB';e={[math]::Round($_.FreePhysicalMemory/1MB,1)}}

# llama-server প্রসেসের RAM
Get-Process llama-server | Select Name, @{n='RAM_GB';e={[math]::Round($_.WS/1GB,2)}}
```

```bash
# Bash
watch -n 2 nvidia-smi
free -h
ps aux | grep llama-server
```

**স্বাভাবিক চিত্র:**

- VRAM ব্যবহার **১০–১১.৫ GB** → ভালো (বাকিটা Windows নেয়)।
- VRAM **১২ GB পূর্ণ** + গতি হঠাৎ কমে গেছে → মেমরি ওভারফ্লো; `-c` কমান।
- সার্ভার লগে `tokens per second` দেখুন — Qwen3-Coder-30B-তে ২০+ ভালো।

---

## ১৩. ট্রাবলশুটিং

| সমস্যা | কারণ | সমাধান |
|--------|-------|---------|
| `error: invalid argument: \` | PowerShell-এ `\` ব্যবহার | `` ` `` ব্যবহার করুন বা এক লাইনে লিখুন |
| `-ngl : The term '-ngl' is not recognized` | আগের লাইন আলাদা কমান্ড হয়ে গেছে | একই — ব্যাকটিক শেষ অক্ষর কিনা দেখুন (পরে স্পেস থাকলে কাজ করে না) |
| `llama-server` চেনে না | PATH-এ নেই | `winget install llama.cpp` বা ফোল্ডার PATH-এ যোগ করুন, নতুন টার্মিনাল খুলুন |
| `CUDA out of memory` | VRAM ছোট | `-c` কমান → `--n-cpu-moe` বাড়ান → `-ngl` কমান → ছোট মডেল |
| GPU ব্যবহারই হচ্ছে না | CPU-only বিল্ড | `llama-server --list-devices` চালান; `cu12` বা `vulkan` বিল্ড নামান |
| খুব ধীর (<৫ tok/s) | অনেক লেয়ার CPU-তে | `--n-cpu-moe` কমান; Task Manager-এ GPU মেমরি দেখুন |
| Claude Code ফাঁকা/অদ্ভুত উত্তর | কনটেক্সট কম | `-c 32768`+ দিন, `-np 1` দিন |
| Claude Code `model not found` | alias মেলেনি | `ANTHROPIC_*MODEL` = সার্ভারের `--alias` |
| Claude Code `401` বা লগইন চায় | টোকেন নেই | `ANTHROPIC_AUTH_TOKEN="local"` সেট করুন |
| Claude Code প্রতি টার্নে ধীর | প্রম্পট ক্যাশ মিস | `CLAUDE_CODE_ATTRIBUTION_HEADER=0` সেট করুন |
| টুল কল কাজ করে না / এজেন্ট লুপে | টেমপ্লেট বা মডেলে টুল সাপোর্ট নেই | `--jinja` দিন; Qwen3-Coder / gpt-oss / Devstral ব্যবহার করুন; ৭B মডেলে সীমিত |
| `Address already in use` | ৮০৮০ পোর্ট ব্যস্ত | `--port 8081` দিন, এজেন্টের URL-ও বদলান; অথবা পুরনো সার্ভার বন্ধ করুন |
| Qwen Code কানেক্ট হচ্ছে না | URL-এ `/v1` নেই | `OPENAI_BASE_URL=http://127.0.0.1:8080/v1` |
| ডাউনলোড ধীর/আটকে যায় | নেটওয়ার্ক | আবার চালান (রিজিউম হয়); অথবা `hf download` ব্যবহার করুন |

### 🔎 ডিবাগ চেকলিস্ট (ক্রমানুসারে)

1. `llama-server --version` → কাজ করছে?
2. `llama-server --list-devices` → RTX 3060 দেখাচ্ছে?
3. সার্ভার চালু → `curl.exe http://127.0.0.1:8080/health` → `ok`?
4. `curl.exe http://127.0.0.1:8080/v1/models` → alias ঠিক আছে?
5. সরাসরি curl দিয়ে একটি চ্যাট রিকোয়েস্ট → উত্তর আসে?
6. **তারপরই** এজেন্ট (`claude`/`qwen`) চালান।

---

## ✅ দ্রুত শুরু (সারসংক্ষেপ)

```powershell
# ১. টার্মিনাল ১ — সার্ভার (একবারে এক লাইন)
llama-server -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M --alias qwen3-coder --host 127.0.0.1 --port 8080 -ngl 99 --n-cpu-moe 30 -c 32768 -np 1 -fa on -ctk q8_0 -ctv q8_0 --jinja

# ২. টার্মিনাল ২ — টেস্ট
curl.exe http://127.0.0.1:8080/health

# ৩. Claude Code
$env:ANTHROPIC_BASE_URL="http://127.0.0.1:8080"; $env:ANTHROPIC_AUTH_TOKEN="local"; $env:ANTHROPIC_API_KEY=""; $env:ANTHROPIC_MODEL="qwen3-coder"; $env:ANTHROPIC_DEFAULT_SONNET_MODEL="qwen3-coder"; $env:ANTHROPIC_DEFAULT_HAIKU_MODEL="qwen3-coder"; $env:CLAUDE_CODE_ATTRIBUTION_HEADER="0"
claude

# অথবা Qwen Code
$env:OPENAI_BASE_URL="http://127.0.0.1:8080/v1"; $env:OPENAI_API_KEY="local"; $env:OPENAI_MODEL="qwen3-coder"
qwen
```

---

## ১৪. মডেল ইনস্টল ও সম্পূর্ণ মুছে ফেলা

### ১৪.১ মডেল ফাইল কোথায় থাকে

| টুল | ফোল্ডার | কী থাকে |
|------|---------|----------|
| `llama-server -hf` / `llama-cli -hf` | `C:\Users\<আপনি>\.cache\huggingface\hub\models--<org>--<repo>\` | GGUF মডেল (ডাউনলোড চলাকালীন `.downloadInProgress` ফাইল) |
| `hf download --local-dir` | আপনার দেওয়া ফোল্ডার (যেমন `C:\models\`) | GGUF মডেল |
| LM Studio | `C:\Users\<আপনি>\.lmstudio\models\` | LM Studio-র ডাউনলোড করা মডেল |
| Ollama | `C:\Users\<আপনি>\.ollama\models\` | Ollama মডেল |

> ⚠️ **ডাউনলোড মাঝপথে থামালে** আংশিক ফাইল (`.downloadInProgress`) পড়ে থাকে এবং ডিস্ক দখল করে। সেটাও মুছতে হবে।

### ১৪.২ কী কী ইনস্টল আছে দেখুন

**PowerShell:**

```powershell
# ক্যাশের মডেলগুলো ও সাইজ
Get-ChildItem "$HOME\.cache\huggingface\hub" -Directory | ForEach-Object {
  $size = (Get-ChildItem $_.FullName -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
  [pscustomobject]@{ Name = $_.Name; GB = [math]::Round($size/1GB,2) }
}

# অন্য কোথাও পড়ে থাকা .gguf ফাইল (সময় লাগতে পারে)
Get-ChildItem "$HOME","C:\models" -Recurse -Include *.gguf,*.downloadInProgress -ErrorAction SilentlyContinue |
  Select FullName, @{n='GB';e={[math]::Round($_.Length/1GB,2)}}
```

**Bash:**

```bash
du -sh ~/.cache/huggingface/hub/*
find ~ /c/models -iname "*.gguf" -o -iname "*.downloadInProgress" 2>/dev/null
```

### ১৪.৩ মডেল মোছা (স্থায়ীভাবে)

> 🛑 **মুছলে আর ফেরত আসে না** (Recycle Bin-এ যায় না)। কমান্ড চালানোর আগে ১৪.২-এর তালিকা দেখে নিন। মুছতে হলে **আগে `llama-server` বন্ধ করুন**, নইলে ফাইল লক থাকে।

**ধাপ ১ — চলমান সার্ভার বন্ধ করুন:**

```powershell
Get-Process llama-server, llama-cli -ErrorAction SilentlyContinue | Stop-Process -Force
```

```bash
taskkill //F //IM llama-server.exe      # Git Bash
pkill llama-server                       # Linux / WSL
```

**ধাপ ২ — একটি নির্দিষ্ট মডেল মুছুন:**

```powershell
# উদাহরণ: TwIL-LM মডেল
Remove-Item "$HOME\.cache\huggingface\hub\models--webAI-Official--TwIL-LM" -Recurse -Force
```

```bash
rm -rf ~/.cache/huggingface/hub/models--webAI-Official--TwIL-LM
```

**ধাপ ৩ — llama.cpp-এর সব মডেল একসাথে মুছুন (ক্যাশ খালি করা):**

```powershell
Remove-Item "$HOME\.cache\huggingface\hub\models--*GGUF*", "$HOME\.cache\huggingface\hub\models--webAI-Official--TwIL-LM" -Recurse -Force -ErrorAction SilentlyContinue
```

> এই ফোল্ডারে অন্য প্রজেক্টের মডেলও থাকতে পারে (যেমন `sentence-transformers/...` যা Python লাইব্রেরি ব্যবহার করে)। সেগুলো মুছলে পরের বার আবার ডাউনলোড হবে, কোনো ক্ষতি নেই; তবু যেগুলো রাখতে চান সেগুলো বাদ দিন।

**ধাপ ৪ — `hf download --local-dir` দিয়ে নামানো মডেল:**

```powershell
Remove-Item C:\models\qwen2.5-coder-7b -Recurse -Force
```

**ধাপ ৫ — যাচাই (ডিস্কে কিছু বাকি নেই তো?):**

```powershell
Get-ChildItem "$HOME\.cache\huggingface\hub" -Directory     # ফাঁকা বা অপ্রয়োজনীয় কিছু নেই
Get-ChildItem "$HOME","C:\models" -Recurse -Include *.gguf,*.downloadInProgress -ErrorAction SilentlyContinue
```

### ১৪.৪ হেল্পার: ক্যাশ থেকে একটি মডেল মোছার ফাংশন

```powershell
function Remove-LlmModel {
  param([Parameter(Mandatory)][string]$Pattern)   # যেমন: Qwen3-Coder
  Get-Process llama-server -ErrorAction SilentlyContinue | Stop-Process -Force
  $hits = Get-ChildItem "$HOME\.cache\huggingface\hub" -Directory | Where-Object Name -like "*$Pattern*"
  if (-not $hits) { Write-Host "কিছু পাওয়া যায়নি"; return }
  $hits | ForEach-Object { Write-Host "মুছছি: $($_.Name)" -ForegroundColor Yellow }
  $hits | Remove-Item -Recurse -Force
}
# ব্যবহার: Remove-LlmModel Qwen3-Coder
```

### ১৪.৫ অন্যান্য টুলের মডেল

```powershell
ollama list ; ollama rm <মডেল-নাম>          # Ollama
# LM Studio: অ্যাপে My Models → ট্র্যাশ আইকন, অথবা %USERPROFILE%\.lmstudio\models মুছুন
```

> 📌 LM Studio-র ভেতরে `.lmstudio\.internal\bundled-models` ফোল্ডারে একটি ছোট embedding মডেল (`nomic-embed-text`) থাকে। এটা অ্যাপের অংশ, ইউজার-মডেল নয়; অ্যাপ আনইনস্টল না করলে এটা মুছবেন না।

---

## ১৫. A–Z: Qwen3-Coder-30B + Claude Code Desktop

### ধাপ ০ — আগে নিশ্চিত হোন

```powershell
nvidia-smi                          # RTX 3060 12GB দেখাচ্ছে?
llama-server --version              # ইনস্টল আছে?
Get-PSDrive C | Select Free         # কমপক্ষে ২৫ GB ফাঁকা (মডেল ~১৮ GB)
```

### ধাপ ১ — মডেল ডাউনলোড (প্রথমবার, ~১৮ GB)

`llama-server` চালালে নিজেই ডাউনলোড করে, কিন্তু আগে আলাদা ডাউনলোড করলে মাঝপথে থামলেও রিজিউম করা যায় এবং সার্ভার চালু হতে দেরি হয় না।

```powershell
pip install -U "huggingface_hub[cli]"
hf download unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF --include "*Q4_K_M*"
```

```bash
pip install -U "huggingface_hub[cli]"
hf download unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF --include "*Q4_K_M*"
```

> ডাউনলোড মাঝপথে বন্ধ হলে একই কমান্ড আবার চালান, বাকি অংশ থেকে শুরু হবে। ফাইল `~\.cache\huggingface\hub\models--unsloth--Qwen3-Coder-30B-A3B-Instruct-GGUF\` ফোল্ডারে যাবে।

### ধাপ ২ — সার্ভার চালু (টার্মিনাল ১, খোলা রাখুন)

**PowerShell (এক লাইনে):**

```powershell
llama-server -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M --alias qwen3-coder --host 127.0.0.1 --port 8080 -ngl 99 --n-cpu-moe 30 -c 65536 -np 1 -fa on -ctk q8_0 -ctv q8_0 --jinja
```

**Bash:**

```bash
llama-server \
  -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_M \
  --alias qwen3-coder --host 127.0.0.1 --port 8080 \
  -ngl 99 --n-cpu-moe 30 -c 65536 -np 1 \
  -fa on -ctk q8_0 -ctv q8_0 --jinja
```

**প্রতিটি অংশের মানে:**

| অংশ | কাজ |
|------|------|
| `-hf ...:Q4_K_M` | Hugging Face-এর মডেল (ক্যাশে থাকলে নতুন ডাউনলোড হয় না) |
| `--alias qwen3-coder` | API-তে মডেলের নাম; Claude Code-এও এই নামই দিতে হবে |
| `-ngl 99` | সব লেয়ার GPU-তে পাঠানোর চেষ্টা |
| `--n-cpu-moe 30` | MoE এক্সপার্টের একটি অংশ CPU/RAM-এ রাখে, যাতে 12 GB VRAM-এ ধরে |
| `-c 65536` | ৬৪K কনটেক্সট (Claude Code-এর জন্য যথেষ্ট) |
| `-np 1` | একটি স্লট, নইলে কনটেক্সট ভাগ হয়ে যায় |
| `-fa on`, `-ctk/-ctv q8_0` | Flash Attention ও KV cache অর্ধেক সাইজে |
| `--jinja` | টুল কলিং-এর টেমপ্লেট (Claude Code-এর জন্য আবশ্যক) |

**সফল হলে** লগের শেষে `server is listening on http://127.0.0.1:8080` দেখাবে।

**টিউনিং:** `nvidia-smi -l 2` চালিয়ে VRAM দেখুন।
- `CUDA out of memory` → `--n-cpu-moe 36` বা `-c 32768` করুন।
- VRAM ১০ GB-এর নিচে ও গতি কম → `--n-cpu-moe 24` করুন (যত কম, তত বেশি GPU-তে)।

### ধাপ ৩ — সার্ভার টেস্ট (টার্মিনাল ২)

```powershell
curl.exe http://127.0.0.1:8080/health
curl.exe http://127.0.0.1:8080/v1/models
```

প্রথমটিতে `{"status":"ok"}` এবং দ্বিতীয়টিতে `qwen3-coder` নাম দেখাতে হবে। না দেখালে এজেন্টে যাবেন না, [ট্রাবলশুটিং](#১৩-ট্রাবলশুটিং) দেখুন।

### ধাপ ৪ — Claude Code Desktop অ্যাপের সাথে কানেক্ট

ডেস্কটপ অ্যাপ টার্মিনালের `$env:` ভ্যারিয়েবল পায় না (অ্যাপ আলাদা প্রসেস)। তাই সেটিংস ফাইলে `env` ব্লক দিতে হয়। এই ফাইল Claude Code CLI ও Desktop অ্যাপ দুটোতেই প্রযোজ্য।

**১) ফাইল খুলুন (না থাকলে তৈরি হবে):**

```powershell
notepad "$HOME\.claude\settings.json"
```

**২) নিচের `env` ব্লক যোগ করুন** (ফাইলে আগে থেকে অন্য সেটিংস থাকলে সেগুলো রেখে শুধু `"env"` অংশ মার্জ করুন):

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "http://127.0.0.1:8080",
    "ANTHROPIC_AUTH_TOKEN": "local",
    "ANTHROPIC_MODEL": "qwen3-coder",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "qwen3-coder",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "qwen3-coder",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "qwen3-coder",
    "CLAUDE_CODE_ATTRIBUTION_HEADER": "0",
    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"
  }
}
```

> ⚠️ `ANTHROPIC_BASE_URL`-এ শেষে `/v1` দেবেন না। `ANTHROPIC_MODEL`-এর মান সার্ভারের `--alias` এর সাথে হুবহু মিলতে হবে।

**৩) অ্যাপ সম্পূর্ণ বন্ধ করে আবার খুলুন** (সিস্টেম ট্রে থেকেও Quit করুন), তারপর Code ট্যাবে নতুন সেশন শুরু করুন।

**৪) যাচাই:** সেশনে ছোট একটি প্রশ্ন করুন (যেমন "একটি Python hello world ফাইল বানাও")। সার্ভারের টার্মিনালে রিকোয়েস্ট লগ দেখা গেলে কানেক্ট হয়েছে।

> ⚠️ **এটা সব সেশনের জন্য কার্যকর।** `settings.json`-এ থাকা অবস্থায় Claude Code সবসময় লোকাল সার্ভারে যাবে; সার্ভার বন্ধ থাকলে এরর দেখাবে। আসল Claude-এ ফিরতে `env` ব্লকটি মুছে দিন (বা ফাইলটি ব্যাকআপ রেখে বদলান)। প্রয়োজনে প্রজেক্ট ফোল্ডারে `.claude\settings.local.json`-এ একই ব্লক দিলে শুধু ওই প্রজেক্টে লোকাল মডেল চলবে।

**বিকল্প (CLI টার্মিনালে):** আগের [৯ নং অংশ](#৯-claude-code-কানেক্ট-করা) দেখুন।

### ধাপ ৫ — প্রতিদিনের ব্যবহার

1. টার্মিনাল ১: ধাপ ২-এর `llama-server` কমান্ড চালান এবং `listening` না দেখা পর্যন্ত অপেক্ষা করুন (মডেল লোড হতে ১–২ মিনিট)।
2. Claude Code Desktop খুলে কাজ করুন।
3. কাজ শেষে টার্মিনাল ১-এ `Ctrl+C` দিয়ে সার্ভার বন্ধ করুন, VRAM খালি হবে।

### ধাপ ৬ — সব মুছে ফেলতে চাইলে

```powershell
Get-Process llama-server -ErrorAction SilentlyContinue | Stop-Process -Force
Remove-Item "$HOME\.cache\huggingface\hub\models--unsloth--Qwen3-Coder-30B-A3B-Instruct-GGUF" -Recurse -Force
```

এরপর `settings.json` থেকে `env` ব্লকটিও মুছে দিন। বিস্তারিত [১৪ নং অংশে](#১৪-মডেল-ইনস্টল-ও-সম্পূর্ণ-মুছে-ফেলা)।

### সম্ভাব্য সমস্যা (Desktop অ্যাপ)

| সমস্যা | কারণ | সমাধান |
|--------|-------|---------|
| অ্যাপ এখনও আসল Claude ব্যবহার করছে | `settings.json` লোড হয়নি | অ্যাপ সম্পূর্ণ Quit করে খুলুন; JSON-এ কমা/ব্র্যাকেট ভুল আছে কিনা দেখুন |
| `Connection refused` / এরর | সার্ভার চলছে না | টার্মিনাল ১-এ সার্ভার চালু করুন, `curl.exe .../health` টেস্ট করুন |
| `model not found` | alias মেলেনি | `--alias` ও `ANTHROPIC_MODEL` এক করুন |
| উত্তর বারবার একই বাক্য | কনটেক্সট শেষ | `-c` বাড়ান (৬৪K+) |
| `401` বা লগইন চায় | টোকেন নেই | `ANTHROPIC_AUTH_TOKEN` দিন |

> 📌 Desktop অ্যাপের ভার্সনভেদে সেটিংস ফাইল লোড করার আচরণ বদলাতে পারে। `env` ব্লক কাজ না করলে CLI পদ্ধতি (৯ নং অংশ) ব্যবহার করুন।

---

> 📌 **নোট:** llama.cpp খুব দ্রুত বদলায়। কোনো ফ্ল্যাগ না চললে `llama-server --help` চালিয়ে আপনার ভার্সনের (`b12855`) সাপোর্টেড ফ্ল্যাগ দেখে নিন। মডেলের রিপোজিটরি নামও Hugging Face-এ যাচাই করুন।
