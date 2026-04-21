# Nada Souksavong

import datetime as dt
dt.datetime.strptime('31/01/22 23:59:59.999999',
                     '%d/%m/%y %H:%M:%S.%f')

dt.datetime.now().strftime('%a %d %b %Y, %I:%M%p')


tasks = []



 # Function to display the menu options

def display_menu():
    
    print("----- To-Do List Menu -----")
    print("\n1. Add Task") # \n is used to add a new line before displaying the menu options
    print("2. Edit Task")
    print("3. Remove Task")
    print("4. Exit")


while True:
    display_menu()

# Get user's choice
    choice = input("Enter your choice:")

# Check user's choice and perform the corresponding action

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task) # Append is used to add the task to the end of the list of tasks
        print("Task added!")

   # Edit task
    elif choice == '2':
        if tasks:
            for index, task in enumerate(tasks): # enumerate allows us to loop through the tasks and get both the index and the task itself
                print(f"{index + 1}. {task}") # Shows the index and the task to the user, index + 1 is used to display the index starting from 1 instead of 0
            try: 
                task_index = int(input("Enter task to edit: ")) - 1 # Subtract 1 from the user's input to get the correct index in the list of tasks
                new_task = input("Enter new task: ")
                tasks[task_index] = new_task
                print("Task edited successfully.")
            except IndexError: # Catch the IndexError if the user enters an inddex that is out of range of the tasks list
                print("Invalid index.")
            except ValueError: # Catch the ValueError if the user enters a non-integer value for the task index
                print("Please enter a valid number.")
        else:
            print("No tasks available to edit.")
# Remove task
    elif choice == '3':
     if tasks:
            for index, task in enumerate(tasks):
                   print(f"{index + 1}. {task}")

                   try:
                        task_index = int(input("Enter task index to remove: "))
                        if 0<= task_index < len(tasks): # Check if the task index is valid
                             tasks.pop(task_index) # Remove the task at a specified index using the pop method
                             print("Task removed.")
                        else:
                             print("Invalid Index.")
                    
                        
                   except ValueError:
                        print("Please enter a valid number.")
                   except:
                        print("No tasks available to remove.") 

    
 # Exit
    elif choice == '4':
        print("Exitting the To-Do list...")
        break # Break is used to exit the loop when the user selects the exit option
    
    else:
        print("Invalid choice. Please select the choices available.")

        
