import random

# A list of possible answers
responses = [
    "Yes, definitely!",
    "Ask again later.",
    "No way, absolutely not.",
    "Concentrate and ask again.",
    "Signs point to yes."
]

print("=== MAGIC 8-BALL ===")
# This lets the user type a question, but we don't even need to save it!
input("Ask a yes/no question: ")

# Pick a random response from our list and print it
prediction = random.choice(responses)
print(f"The Magic 8-Ball says: {prediction}")