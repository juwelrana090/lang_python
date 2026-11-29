# -*- coding: utf-8 -*-
"""
functions.py — Python ফাংশনগুলোর সম্পূর্ণ বাংলা উদাহরণ
=====================================================
রান করতে: python functions.py

এই ফাইলে ৬টি অংশ আছে:
  ১. Basic function
  ২. Default params + named arguments
  ৩. Multiple return values (tuple unpacking)
  ৪. Lambda (arrow function)
  ৫. *args  (rest params)
  ৬. **kwargs (named rest params)
  ৭. Bonus: আসল দুনিয়ার ML config উদাহরণ
  ৮. Bonus: সাবধানতার জায়গা (mutable default argument)
"""


def section(title):
    """প্রতিটি অংশের আগে সুন্দরভাবে প্রিন্ট করার হেল্পার।"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


# =====================================================================
# ১. Basic function
# =====================================================================
section("১. Basic function")

def greet(name):
    """নাম নিয়ে Hello রিটার্ন করে।"""
    return f"Hello {name}"

print(greet("Rahim"))          # Hello Rahim
print(greet("Karim"))          # Hello Karim
print(greet("Sultana"))        # Hello Sultana


# =====================================================================
# ২. Default params + named arguments
# =====================================================================
section("২. Default params + named arguments")

def train(model_name, epochs=3, lr=0.0002):
    """
    model_name → required (না দিলে error)
    epochs     → default 3
    lr         → default 0.0002
    """
    print(f"   Training {model_name} for {epochs} epochs (lr={lr})")
    return {"status": "done", "epochs": epochs}

print("(a) শুধু required argument:")
train("llama3")

print("(b) epochs নিজে দিলাম, lr default:")
train("mistral", epochs=5)

print("(c) সব নিজে দিলাম:")
train("gpt", epochs=10, lr=0.001)

print("(d) named argument — order নিয়ে ভাবতে হয় না:")
train(epochs=7, model_name="phi3")   # model_name পরে দিলেও সমস্যা নেই


# =====================================================================
# ৩. Multiple return values (tuple unpacking)
# =====================================================================
section("৩. Multiple return values")

def get_stats(numbers):
    """
    min, max, avg একসাথে রিটার্ন করে।
    আসলে এটা একটা tuple রিটার্ন করে।
    """
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

result = get_stats([1, 5, 3, 9, 2])
print("পুরো tuple    :", result)
print("tuple type    :", type(result))

low, high, avg = get_stats([1, 5, 3, 9, 2])
print(f"unpack করার পর → low={low}, high={high}, avg={avg}")

print("\nবাংলা উদাহরণ — পরীক্ষার রেজাল্ট:")
def exam_result(bangla, english, math):
    total = bangla + english + math
    average = total / 3
    return total, average

total, average = exam_result(80, 90, 70)
print(f"   মোট: {total}, গড়: {average}")


# =====================================================================
# ৪. Lambda (arrow function-এর মতো)
# =====================================================================
section("৪. Lambda")

# সাধারণ ফাংশন
def double_def(x):
    return x * 2

# একই জিনিস lambda দিয়ে
double_lambda = lambda x: x * 2

print("def দিয়ে    :", double_def(5))       # 10
print("lambda দিয়ে :", double_lambda(5))    # 10

# filter + lambda — জোড় সংখ্যা বের করা
nums = [1, 2, 3, 4, 5, 6, 7, 8]
evens = list(filter(lambda x: x % 2 == 0, nums))
print("জোড় সংখ্যা  :", evens)              # [2, 4, 6, 8]

# map + lambda — প্রতিটিকে 10 দিয়ে গুণ
times_ten = list(map(lambda x: x * 10, nums))
print("১০ দিয়ে গুণ :", times_ten)          # [10, 20, 30, 40, 50, 60, 70, 80]

# sorted + lambda — দ্বিতীয় element দিয়ে সাজানো
students = [("Rahim", 85), ("Karim", 92), ("Sultana", 78)]
sorted_students = sorted(students, key=lambda s: s[1], reverse=True)
print("মার্ক দিয়ে সাজানো:", sorted_students)


# =====================================================================
# ৫. *args — rest params
# =====================================================================
section("৫. *args")

def add_all(*numbers):
    """
    যত ইচ্ছা positional argument নেয়।
    numbers ভিতরে একটা tuple হয়ে যায়।
    """
    print(f"   numbers = {numbers} (type={type(numbers).__name__})")
    return sum(numbers)

print("add_all(1, 2)              →", add_all(1, 2))
print("add_all(1, 2, 3, 4, 5)     →", add_all(1, 2, 3, 4, 5))
print("add_all()                  →", add_all())

print("\nবাংলা উদাহরণ — কয়েক বিষয়ের মার্ক:")
def marks_sum(*marks):
    print(f"   {len(marks)} টি বিষয়ের মার্ক পাওয়া গেছে: {marks}")
    return sum(marks)

print("মোট:", marks_sum(80, 90, 75))
print("মোট:", marks_sum(100, 95))

print("\n*args এর আগে সাধারণ param:")
def show(first, *rest):
    print(f"   first={first}, rest={rest}")

show(1, 2, 3, 4)   # first=1, rest=(2, 3, 4)


# =====================================================================
# ৬. **kwargs — named rest params
# =====================================================================
section("৬. **kwargs")

def create_model(**config):
    """
    যত ইচ্ছা named argument (key=value) নেয়।
    config ভিতরে একটা dict হয়ে যায়।
    """
    print(f"   config = {config}")
    print(f"   type   = {type(config).__name__}")
    return config

print("প্রথম কল:")
create_model(name="llama", size="8b")

print("\nদ্বিতীয় কল — আরও বেশি key:")
create_model(name="gpt", size="4o", quantized=True, temp=0.7)

print("\nখালি কল (কোনো key না দিলে):")
create_model()


# =====================================================================
# ৭. Bonus: আসল দুনিয়ার ML config উদাহরণ
# =====================================================================
section("৭. Bonus — আসল ML config উদাহরণ")

def train_model(**cfg):
    """
    **kwargs দিয়ে ML training config।
    কোনো key না দিলে default ব্যবহার হয়।
    """
    model  = cfg.get("model", "llama3")
    epochs = cfg.get("epochs", 3)
    lr     = cfg.get("lr", 0.0002)
    batch  = cfg.get("batch_size", 32)

    print(f"   → model={model}, epochs={epochs}, lr={lr}, batch={batch}")
    print(f"   full config = {cfg}")
    print()

train_model(model="mistral", epochs=5)
train_model(model="gpt", lr=0.001, batch_size=16, seed=42)
train_model()   # সব default


# =====================================================================
# ৮. Bonus: সাবধানতার জায়গা — mutable default argument
# =====================================================================
section("৮. সাবধানতা — mutable default argument")

print("❌ ভুল পদ্ধতি (default=list):")
def bad_append(item, items=[]):        # ← এটা বাগ
    items.append(item)
    return items

print("   1st call:", bad_append("a"))     # ['a']
print("   2nd call:", bad_append("b"))     # ['a', 'b']  ← এটা চাওনি!
print("   3rd call:", bad_append("c"))     # ['a', 'b', 'c']
print("   → কারণ: default list একবারই তৈরি হয়, বারবার reuse হয়।\n")

print("✅ ঠিক পদ্ধতি (default=None, ভিতরে list বানানো):")
def good_append(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print("   1st call:", good_append("a"))     # ['a']
print("   2nd call:", good_append("b"))     # ['b']
print("   3rd call:", good_append("c"))     # ['c']


# =====================================================================
# সব শেষ — সব একসাথে সংক্ষিপ্ত রিভিউ
# =====================================================================
section("সংক্ষিপ্ত রিভিউ — সব একসাথে")

def quick_demo():
    # basic
    print("basic   :", greet("Duniya"))

    # default + named
    train("tiny-llama", epochs=2)

    # multiple return
    lo, hi, av = get_stats([10, 20, 30])
    print("multi   :", lo, hi, av)

    # lambda
    print("lambda  :", (lambda x: x ** 2)(6))   # 36

    # *args
    print("*args   :", add_all(10, 20, 30))

    # **kwargs
    print("**kwargs:", create_model(a=1, b=2))

quick_demo()


print("\n" + "=" * 60)
print("  ✅ সব উদাহরণ সফলভাবে রান হয়েছে!")
print("=" * 60)