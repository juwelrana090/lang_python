# Basic function
def greet(name):
    return f"Hello {name}"

# Default params
def train(model_name, epochs=3, lr=0.0002):
    print(f"Training {model_name} for {epochs} epochs")
    return {"status": "done", "epochs": epochs}

train("llama3")            # defaults ব্যবহার
train("mistral", epochs=5) # named arg

# Multiple return values
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

low, high, avg = get_stats([1, 5, 3, 9, 2])

# Lambda = arrow function
double = lambda x: x * 2  # const double = x => x * 2
evens = list(filter(lambda x: x % 2 == 0, [1,2,3,4,5]))

# *args = rest params
def add_all(*numbers):  # function addAll(...numbers)
    return sum(numbers)

# **kwargs = named rest params
def create_model(**config):
    print(config)  # {'name': 'llama', 'size': '8b'}