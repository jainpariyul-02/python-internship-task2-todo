TODO_FILE = "todo_list.txt" #defining file name
def load_task():
    """Loads task from the text file into Python list."""
    try: 
        #'r' oepns the file for reading
        with open(TODO_FILE, 'r') as file:
            tasks = [line.strip() for line in  file if line.strip()] # strip() removes extra space and newline from each line
        return tasks
    except FileNotFoundError:
        return[]

def save_tasks(tasks):
    """Write the current list of tasks back to the text file."""
    with open(TODO_FILE, 'w') as file:
        for task in tasks:
            file.write(task + '\n')

def view_tasks(tasks):
    """Dispaly all atsks with their index."""
    if not tasks:
        print("\nYour to-do list is empty!")
        return
    print("\n--- TO-DO LIST ---")
    for index, task in enumerate(tasks,1):
        print(f"{index}.{task}")
        print("------------------\n")

def add_task(tasks):
    """Prompts user for a task and adds it to the list."""
    task = input("Enter the new task:").strip()
    if task:
        tasks.append(task)
        print(f"Task '{task}' added.")
    else:
        print("Task cannot be empty.")

def remove_task(tasks):
    """Prompts user for a task number and removes it."""
    view_tasks(tasks)
    if not tasks:
        return       
    try:
        task_num = int(input("Enter the number of the task to remove:"))
        #check if the number is valid
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task}' removed.")
        else:
            print("Invalid task number.")
    except ValueError:  
        print("Invalid input. Please enter a number.")    

def run_todo_app():
    tasks = load_task()

    while True:
        print("\nTo-Do Manager")
        print("1. View tasks")
        print("2. Add Task")
        print("3. Remove Task ")
        print("4. Exit and Save")
        
        choice = input("Enter your Choice(1-4):")
        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks) 
        elif choice == '3':
            remove_task(tasks)
        elif choice == '4':
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid Choice. Please try again.")

#Entry point for app
if __name__ == "__main__":
    run_todo_app()