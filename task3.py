items = {
    "Avengers": ["action", "movie"],
    "Batman": ["action", "movie"],
    "Spiderman": ["action", "movie"],
    "Friends": ["comedy", "series"],
    "Mr Bean": ["comedy"],
    "Naruto": ["anime", "action"],
    "Death Note": ["anime", "thriller"]
}

user_interest = input("Enter your interest (action, comedy, anime): ").lower()

recommendations = []

for item, categories in items.items():
    if user_interest in categories:
        recommendations.append(item)

print("\nRecommended for you:")
for rec in recommendations:
    print("-", rec)
