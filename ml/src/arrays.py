# LIST = JS Array
models = ["llama", "mistral", "phi"]
models.append("qwen")         # .push()
models.insert(0, "deepseek")  # .unshift() equivalent
models.pop()                   # .pop()
print(models[-1])              # last item (JS-এ নেই)
print(models[1:3])             # slice

# List comprehension = .map() + .filter()
big_upper = [m.upper() for m in models if len(m) > 4]

# DICT = JS Object
config = {
    "model": "llama3",
    "epochs": 3,
    "learning_rate": 0.0002
}
print(config.get("missing", "default"))  # config.missing ?? "default"
merged = {**config, "new_key": True}     # { ...config, newKey: true }

# TUPLE = immutable array
coords = (10.5, 55.3)
x, y = coords  # destructuring

# SET
unique = {"apple", "banana", "apple"}  # {"apple", "banana"}