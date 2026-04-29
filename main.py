import json
from datetime import datetime

FILE_NAME = "data.json"

def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def send_message(user, data):
    msg = input("Enter your message: ").strip()

    if not msg:
        print("Message cannot be empty.")
        return

    data.append({
        "user": user,
        "message": msg,
        "time": datetime.now().strftime("%H:%M")
    })

    save_data(data)
    print("Message sent!")

def view_msg(data):
    if not data:
        print("\n📭 No messages yet.\n")
        return

    print("\n📜 --- Chat History ---\n")

    for item in data:
        print(f"[{item['time']}] {item['user']}:")
        print(f"   {item['message']}\n")

data = load_data()

while True:  
    print("\n--- Chat App ---")
    user = input("Enter your name (or type 'exit' to quit): ").strip().title()

    if user.lower() == "exit":
        print("Goodbye!")
        break

    if not user:
        print("Name cannot be empty.")
        continue

    print(f"Welcome {user}!")

    while True:
        print("\n1. Send Message")
        print("2. View Messages")
        print("3. Logout")

        while True:
            try:
                choice = int(input("Enter your choice: "))
                if choice not in [1, 2, 3]:
                    print("Enter 1, 2, or 3.")
                    continue
                break
            except ValueError:
                print("Enter a valid number.")

        if choice == 1:
            send_message(user, data)

        elif choice == 2:
            view_msg(data)

        elif choice == 3:
            print("Logging out...\n")
            break   