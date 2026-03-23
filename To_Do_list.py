# Nada Souksavong

tasks = []


def display_menu():
    print("\n1. Add Task")
    print("2. Edit Task")
    print("3. Remove Task")
    print("4. Exit")

while True:
    display_menu()

    choice = input("Enter your choice:")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")

   
   
    elif choice == '2':
        if tasks:
            for index, task in enumerate(tasks):
                print(f"{index + 1}. {task}")
            try:
                task_index = int(input("Enter task to edit: ")) - 1
                new_task = input("Enter new task: ")
                tasks[task_index - 1] = new_task
                print("Task edited successfully.")
            except IndexError:
                print("Invalid index.")
            except ValueError:
                print("Please enter a valid number.")
        else:
            print("No tasks available to edit.")

    elif choice == '3':
     if tasks:
            for index, task in enumerate(tasks):
                   print(f"{index + 1}. {task}")

                   try:
                        task_index = int(input("Enter task index to remove: "))
                        if 0<= task_index < len(tasks):
                             tasks.pop(task_index)
                             print("Task removed.")
                        else:
                             print("Invalid Index.")
                    
                        
                   except ValueError:
                        print("Please enter a valid number.")
                   except:
                        print("No tasks available to remove.") 

    
    
    elif choice == '4':
        print("Exitting the To-Do list...")
        break
    
    else:
        print("Invalid choice. Please select the choices available.")


