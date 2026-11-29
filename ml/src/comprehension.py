users = [
    {"id": 101, "name": "Rahim", "active": True,  "score": 78},
    {"id": 102, "name": "Karim", "active": False, "score": 92},
    {"id": 103, "name": "Nadia", "active": True,  "score": 85},
    {"id": 104, "name": "Sadia", "active": True,  "score": 55},
]

bonuses = [5, 10, 5, 10]  # প্রতিটি ইউজারের জন্য আলাদা বোনাস পয়েন্ট

active_names = [u["name"].upper() for u in users if u["active"]]
# Output: ['RAHIM', 'NADIA', 'SADIA']

user_map = {u["id"]: u["name"] for u in users if u["active"]}
# Output: {101: 'Rahim', 103: 'Nadia', 104: 'Sadia'}

report = []

for user, bonus in zip(users, bonuses):
    if not user["active"]:
        continue  # ইনঅ্যাক্টিভ ইউজার স্কিপ করবে

    final_score = user["score"] + bonus
    status = "Pass" if final_score >= 65 else "Fail"

    report.append({
        "name": user["name"],
        "final_score": final_score,
        "status": status
    })

print(report)

# Output:
# [
#   {'name': 'Rahim', 'final_score': 83, 'status': 'Pass'},
#   {'name': 'Nadia', 'final_score': 90, 'status': 'Pass'},
#   {'name': 'Sadia', 'final_score': 65, 'status': 'Pass'}
# ]

