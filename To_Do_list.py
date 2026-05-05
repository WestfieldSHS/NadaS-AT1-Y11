# Nada Souksavong
import json, os
import datetime as dt

current_user_file = ""
tasks = []

def load_user_file(name):
    """Loads or creates a user file inside /users/"""
    global current_user_file, tasks # Mechanisms for managing user-specific data and automated actions across an entire system or application rather than just a single project or session

    # Ensure folder exists
    if not os.path.exists("users"):
        os.makedirs("users") 

    # Build file path
    current_user_file = f"users/{name}.json"

    # Create file if missing
    if not os.path.exists(current_user_file):
        data = {
            "username": name,
            "to_do_list": [],
            "created_at": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "completed_tasks": [],
            "today_date": ""
        }
        with open(current_user_file, "w") as file:
            json.dump(data, file, indent=4)

    # Load file
    with open(current_user_file, "r") as file:
        data = json.load(file)

    tasks = data["to_do_list"]


def save_user_file():
    """Saves tasks back into the user's personal file"""
    with open(current_user_file, "r") as file:
        data = json.load(file)

    data["to_do_list"] = tasks
    data["updated_at"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S") # Date-time library

    with open(current_user_file, "w") as file:
        json.dump(data, file, indent=4) # Tells Python to take a piece of data (like a dictionary) and save it directly into an open file as a JSON-formatted text


def welcome_message():
    print("Welcome to the To-Do List App!")
    name = input("Please enter your name: ")
    print(f"Hello, {name}! Let's get started with your to-do list! 😊🧠⚡ ")
    date_message()
    load_user_file(name)


def date_message():
    today = dt.date.today()
    print(f"Today's date: {today.strftime('%Y-%m-%d')}")

    created_at = dt.datetime.now()
    print(f"Current date and time: {created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Task list created at: {created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Task list last updated at: {created_at.strftime('%Y-%m-%d %H:%M:%S')}")


def display_menu():
    print("\n----- To-Do List Menu -----")
    print("1. Add Task")
    print("2. Edit Task")
    print("3. Remove Task")
    print("4. View tasks")
    print("5. Exit")  


# Start program
welcome_message()

while True:
    display_menu()
    choice = input("Enter your choice: ")

    # Add task
    if choice == '1': 
        task = input("Enter task: ")
        tasks.append(task) # adding a single new item (task) to the end of an existing list (tasks).
        save_user_file()
        print("Task added!")

    # Edit task
    elif choice == '2':
        if tasks:
            print("\nCurrent tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                task_index = int(input("Enter task number to edit: ")) - 1 
                new_task = input("Enter new task: ")
                tasks[task_index] = new_task
                save_user_file()
                print("Task edited successfully.")
            except (IndexError, ValueError):
                print("Invalid task number.")
        else:
            print("No tasks available to edit.")

    # Remove task
    elif choice == '3':
        if tasks:
            print("\nCurrent tasks:") # /n means new line
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                task_index = int(input("Enter task number to remove: ")) - 1
                tasks.pop(task_index) # Used to remove and return an item from a list named tasks at a specific position
                save_user_file()
                print("Task removed.")
            except (IndexError, ValueError):
                print("Invalid task number.")
        else:
            print("No tasks available to remove.")

    # View tasks
    elif choice == '4':
        if tasks:
            print("\n----- Your Tasks -----")
            for index, task in enumerate(tasks, start=1): # allows you to loop through a collection while keeping track of both the item and its position (index) simultaneously
                print(f"{index}. {task}")
        else:
            print("No tasks available.")

    # Exit
    elif choice == '5':
        print("Exiting the To-Do list...")
        break # End of code, shuts code down

    else:
        print("Invalid choice. Please select one of the options 1–5.")

