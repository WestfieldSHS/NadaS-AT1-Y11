# Nada Souksavong
import json, os
import datetime as dt

user = None # 

# Load tasks from JSON file
with open('user.json', 'r') as file:
    data = json.load(file)


current_user_file = ""
tasks = []

def load_user_file(name):
    global current_user_file, tasks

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
            "today_date": "",
      
    }
        with open(current_user_file, "w") as file:
            json.dump(data, file, indent=4)

    # Load file
    with open(current_user_file, "r") as file:
        data = json.load(file)
    tasks = data["to_do_list"]

def save_user_file(user_obj):
    filename = f"current_user_file"/{user_obj['name'].lower()}.json
    """Saves tasks back into the user's personal file"""
    with open(current_user_file, "r") as file:
        data = json.load(file)

    data["to_do_list"] = tasks
    data["updated_at"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(current_user_file, "w") as file:
        json.dump(user_obj, filename, indent=4)

def welcome_message():
    global user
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

def save_tasks():
    with open('user.json', 'w') as file:
        json.dump(tasks, file, indent=4)

# Start program
welcome_message()

while True:
    display_menu()
    choice = input("Enter your choice: ")

    # Add task
    if choice == '1': # The if statement checks if the user's choice is '1', which corresponds to the "Add Task" option in the menu. If the condition is true, the code block under this if statement will be executed, allowing the user to add a new task to their to-do list.
        task = input("Enter task: ")
        tasks.append(task)
        save_tasks()
        print("Task added!")
        load_user_file(name)
        save_user_file(user_obj)

    # Edit task
    elif choice == '2':
        if tasks:
            print("\nCurrent tasks:") # Display current tasks with numbers/ "/n" means new line
            for index, task in enumerate(tasks, start=1): # Enumerate means to loop through the list and get both the index and the value of each item. The start=1 argument means that the index will start from 1 instead of 0.
                print(f"{index}. {task}")

            try:
                task_index = int(input("Enter task number to edit: ")) - 1
                new_task = input("Enter new task: ")
                tasks[task_index] = new_task
                save_tasks()
                print("Task edited successfully.")
            except (IndexError, ValueError): # IndexError occurs when the user enters a task number that is out of range (e.g., 0 or a number greater than the number of tasks). ValueError occurs when the user enters a non-integer value (e.g., a string or a float) instead of an integer for the task number.
                print("Invalid task number.")
        else:
            print("No tasks available to edit.")

    # Remove task
    elif choice == '3':
        if tasks:
            print("\nCurrent tasks:")
            for index, task in enumerate(tasks, start=1): # Display current tasks with numbers
                print(f"{index}. {task}")

            try:
                task_index = int(input("Enter task number to remove: ")) - 1
                tasks.pop(task_index) # The pop() method removes the item at the specified index from the list and returns it. In this case, it removes the task at the index specified by task_index.
                save_tasks()
                print("Task removed.")
            except (IndexError, ValueError):
                print("Invalid task number.")
        else:
            print("No tasks available to remove.")

             # View tasks
    elif choice == '4':
        if tasks:
            print("\n----- Your Tasks -----")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
        else:
            print("No tasks available.")

    # Exit
    elif choice == '5':
        print("Exiting the To-Do list...")
        break # The break statement is used to exit the while loop when the user chooses option 5 (Exit). It allows the program to terminate gracefully after displaying the exit message.

    else:
        print("Invalid choice. Please select one of the options 1–5.")

