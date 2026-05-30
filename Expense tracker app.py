import json
FILE = "expense.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

def add_expense(amount, category):
    data = load_data()
    data.append({"amount": amount,"category": category})
    save_data(data)

def total_expense():
    data = load_data()
    return sum(item["amount"] for item in data)

add_expense(500, "food")
add_expense(200, "transport")
print(total_expense())