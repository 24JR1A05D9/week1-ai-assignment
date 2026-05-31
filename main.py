import json
from datetime import datetime

with open("tips.json", "r") as file:
    data = json.load(file)

tips = data["tips"]
quotes = data["quotes"]

name = input("Enter your name: ")

print(f"\nHello, {name}! Welcome to Smart Student Assistant.")

while True:
    print("\n1. Generate Study Tips")
    print("2. Generate Motivation Quote")
    print("3. Display Current Date & Time")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        result = tips[0]
        print(result)

    elif choice == "2":
        result = quotes[0]
        print(result)

    elif choice == "3":
        result = str(datetime.now())
        print(result)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
        continue

    with open("output.txt", "a") as file:
        file.write(result + "\n")