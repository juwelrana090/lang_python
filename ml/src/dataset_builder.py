# dataset_builder.py
import json
from pathlib import Path

def create_example(system_prompt, user_message, assistant_response):
    return {
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": assistant_response}
        ]
    }

def save_jsonl(examples, filepath):
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        for example in examples:
            f.write(json.dumps(example) + "\n")
    print(f"Saved {len(examples)} examples to {filepath}")

def validate_examples(examples):
    errors = []
    for i, ex in enumerate(examples):
        if "messages" not in ex:
            errors.append(f"Example {i}: missing 'messages' key")
        elif len(ex["messages"]) < 2:
            errors.append(f"Example {i}: needs at least 2 messages")
    return errors

SYSTEM = "You are an expert NestJS and TypeScript developer."

examples = [
    create_example(SYSTEM,
        "How do I create a NestJS service?",
        "Run `nest generate service users` or create manually with @Injectable() decorator."),
    create_example(SYSTEM,
        "How do I add Swagger to NestJS?",
        "Install @nestjs/swagger, then in main.ts: const config = new DocumentBuilder()..."),
]

errors = validate_examples(examples)
if errors:
    for e in errors: print(f"Error: {e}")
else:
    save_jsonl(examples, "data/train.jsonl")