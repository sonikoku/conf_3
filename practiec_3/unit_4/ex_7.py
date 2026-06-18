users = [
    {"name": "Ivan", "age": 17},
    {"name": "Anna", "age": 22},
    {"name": "Petr", "age": 19},
]

def adults_names(users: list[dict]) -> list[str]:
    return [user["name"] for user in users if user["age"] > 18]

# декларативный стиль