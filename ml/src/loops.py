# IF / ELIF / ELSE (else-if নয়, elif)
score = 85

scores = [80, 85, 90]

# সাধারণ for লুপ দিয়ে:
updated = []
for s in scores:
    updated.append(s + 5)

# List Comprehension দিয়ে (এক লাইনে):
updated = [s + 5 for s in scores]
# Result: [85, 90, 95]

if score >= 90:   grade = "A"
elif score >= 80: grade = "B"
else:             grade = "F"

# Ternary
grade = "Pass" if score >= 60 else "Fail"  # score >= 60 ? "Pass" : "Fail"

# FOR loop
for model in ["llama", "mistral", "phi"]:
    print(model)

# Range (= for i = 0; i < 5; i++)
for i in range(5):         # 0, 1, 2, 3, 4
    print(i)
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8 — step
    print(i)

# Enumerate (index + value)
for i, model in enumerate(model):  # models.forEach((model, i) => ...)
    print(f"{i}: {model}")

# ZIP — দুটো list একসাথে
names = ["Alice", "Bob"]
scores = [90, 85]
for name, score in zip(names, scores):
    print(f"{name}: {score}")


