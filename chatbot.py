VERSION = "1.0"
from datetime import datetime
import random
import os
import csv
chat_history = []
conversation_count = 0

print("=" * 50)
print(f"      BASIC CHATBOT v{VERSION}")
print("=" * 50)


name = input("Enter your name: ")

print(f"Hello {name}")
print("Welcome to my chatbot 😊")
print("Today's Date :", datetime.now().strftime("%d-%m-%Y"))
print("Current Time :", datetime.now().strftime("%I:%M %p"))
def chatbot():

 while True:

    current_time = datetime.now().strftime("%I:%M:%S %p")

    message = input(f"\nYou [{current_time}] : ").lower()
    global conversation_count
    conversation_count += 1

    chat_history.append(("You", message, current_time))

    current_time = datetime.now().strftime("%H:%M:%S")

    commands = ["save", "search", "clear", "stats"]

    if message not in commands:
        chat_history.append(("You", message, current_time))

        # -------------------------
        # Greetings
        # -------------------------

    if message in ["hi", "hello", "hey", "hy", "hyy"]:
            reply = "Hi!"
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

    elif message == "how are you":

            reply = "I'm fine. Thanks!"
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

    elif message == "your name":

            reply = "My name is Python Bot."
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

    elif message == "who made you":

            reply = "Janhvi created me using Python."
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

    elif message == "thank you":

            reply = "You're Welcome 😊"
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

    elif message == "good morning":

            reply = "Good Morning! Have a nice day."
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

    elif message == "good night":

            reply = "Sweet Dreams 🌙"
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

        # -------------------------
        # Help
        # -------------------------

    elif message == "help":

            print("\n========== AVAILABLE COMMANDS ==========")

            print("hello          - Greeting")
            print("hyy            - Greeting")
            print("how are you    - Ask chatbot")
            print("your name      - Bot name")
            print("who made you   - Creator")
            print("date           - Current date")
            print("time           - Current time")
            print("motivate       - Motivation quote")
            print("joke           - Random joke")
            print("calculator     - Calculator")
            print("save           - Save chat")
            print("search         - Search history")
            print("clear          - Clear history")
            print("stats          - Chat statistics")
            print("bye            - Exit")
            continue

        # -------------------------
        # Motivation
        # -------------------------

    elif message == "motivate":

            reply = random.choice(quotes)
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

        # -------------------------
        # Joke
        # -------------------------

    elif message == "joke":

            reply = random.choice(jokes)
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

        # -------------------------
        # Date
        # -------------------------

    elif message == "date":

            reply = datetime.now().strftime("%d-%m-%Y")
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

        # -------------------------
        # Time
        # -------------------------

    elif message == "time":

            reply = datetime.now().strftime("%I:%M:%S %p")
            bot_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot [{bot_time}] : {reply}")
            chat_history.append(("Bot", reply, bot_time))

        # -------------------------
        # Save
        # -------------------------

    elif message == "save":

            save_chat()
            save_chat_csv()
            continue

        # -------------------------
        # Search
        # -------------------------

    elif message == "search":

            search_chat()
            continue

        # -------------------------
        # Clear
        # -------------------------

    elif message == "clear":

            clear_chat()
            continue

        # -------------------------
        # Statistics
        # -------------------------

    elif message == "stats":

            chat_statistics()
            continue

        # -------------------------
        # Calculator
        # -------------------------

    elif message == "calculator":

        try:

                num1 = float(input("Enter first number: "))
                operator = input("Enter operator (+ - * /): ")
                num2 = float(input("Enter second number: "))

                if operator == "+":
                    reply = str(num1 + num2)

                elif operator == "-":
                    reply = str(num1 - num2)

                elif operator == "*":
                    reply = str(num1 * num2)

                elif operator == "/":

                    if num2 == 0:
                        reply = "Cannot divide by zero."

                    else:
                        reply = f"{num1 / num2:.2f}"

                else:
                    reply = "Invalid Operator"

                bot_time = datetime.now().strftime("%I:%M:%S %p")
                print(f"Bot [{bot_time}] : {reply}")
                chat_history.append(("Bot", reply, bot_time))

        except ValueError:

                reply = "Please enter valid numbers."
                bot_time = datetime.now().strftime("%I:%M:%S %p")
                print(f"Bot [{bot_time}] : {reply}")
                chat_history.append(("Bot", reply, bot_time))

        # -------------------------
        # Exit
        # -------------------------

    elif message == "bye":

        save_chat()
        save_chat_csv()

        reply = "👋 Thank you for using Basic Chatbot!\nHave a Nice Day 😊"

        bot_time = datetime.now().strftime("%I:%M:%S %p")
        print(f"Bot [{bot_time}] : {reply}")
        chat_history.append(("Bot", reply, bot_time))

        current_time = datetime.now().strftime("%H:%M:%S")
        chat_history.append(("Bot", reply, current_time))

        break

        # -------------------------
        # Unknown Command
        # -------------------------

    else:

        reply = "❌ Unknown command. Type 'help' to see available commands."
        bot_time = datetime.now().strftime("%I:%M:%S %p")
        print(f"Bot [{bot_time}] : {reply}")
        chat_history.append(("Bot", reply, bot_time))

        # -------------------------
        # Save Bot Reply
        # -------------------------

        current_time = datetime.now().strftime("%H:%M:%S")
        chat_history.append(("Bot", reply, current_time))
quotes = [
    "Believe in yourself.",
    "Success is earned, not given.",
    "Never stop learning.",
    "Dream big and work hard.",
    "Every day is a new opportunity.",
    "Consistency beats talent.",
    "Stay positive and keep coding.",
    "Failures are stepping stones to success."
]
jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did Python go to school? To improve its classes.",
    "Debugging is like being a detective in a crime movie.",
    "Programmer's favorite place? The loop!"
]


def save_chat():

    if len(chat_history) == 0:
        print("\n❌ No chat history available.")
        return

    os.makedirs("chat_history", exist_ok=True)

    with open("chat_history/chat.txt", "w", encoding="utf-8") as file:

        file.write("=" * 50 + "\n")
        file.write("         CHAT HISTORY\n")
        file.write("=" * 50 + "\n\n")
        file.write("Saved On : ")
        file.write(datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))
        file.write("\n\n")

        for sender, message, time in chat_history:

            file.write(f"[{time}] {sender}: {message}\n")

    print("\n✅ Chat history saved successfully!")
    print("📄 File Location : chat_history/chat.txt")

def save_chat_csv():

    if len(chat_history) == 0:
        print("\n❌ No chat history available.")
        return

    os.makedirs("chat_history", exist_ok=True)

    with open(
        "chat_history/chat_history.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(["Time", "Sender", "Message"])

        for sender, message, time in chat_history:

            writer.writerow([time, sender, message])

    print("\n✅ CSV File Saved Successfully!")
    print("📄 File Location : chat_history/chat_history.csv")

def search_chat():

    if len(chat_history) == 0:
        print("\n❌ No chat history available.")
        return

    keyword = input("\nEnter keyword to search: ").lower()

    found = False

    print("\n" + "=" * 50)
    print("         SEARCH RESULTS")
    print("=" * 50)

    for sender, message, time in chat_history:

        if keyword in sender.lower() or keyword in message.lower():

            print(f"[{time}] {sender}: {message}")
            found = True

    if not found:
        print("❌ No matching messages found.")

    print("=" * 50)

def clear_chat():

    if len(chat_history) == 0:
        print("\n❌ Chat history is already empty.")
        return

    print("\n" + "=" * 50)
    print("          CLEAR CHAT HISTORY")
    print("=" * 50)

    confirm = input("Are you sure you want to clear all chat history? (yes/no): ").lower()

    if confirm == "yes":

        chat_history.clear()

        print("\n✅ Chat history cleared successfully!")

    else:

        print("\n❌ Operation Cancelled.")

    print("=" * 50)

def chat_statistics():

    if len(chat_history) == 0:
        print("\n❌ No chat history available.")
        return

    total_messages = len(chat_history)

    user_messages = 0
    bot_messages = 0

    for sender, message, time in chat_history:

        if sender == "You":
            user_messages += 1

        elif sender == "Bot":
            bot_messages += 1

    print("\n" + "=" * 50)
    print("            CHAT STATISTICS")
    print("=" * 50)

    print(f"📝 Total Messages : {total_messages}")
    print(f"👤 User Messages  : {user_messages}")
    print(f"🤖 Bot Messages   : {bot_messages}")
    print(f"💬 Total Conversations : {user_messages}")
    print(f"💬 Conversations : {conversation_count}")

    if total_messages > 0:
        print(f"📊 User %         : {(user_messages / total_messages) * 100:.2f}%")
        print(f"📊 Bot %          : {(bot_messages / total_messages) * 100:.2f}%")

    print("=" * 50)

chatbot()    