from src import operations
    

            
def main():
    tasks = []
    
    while True:
        
        user_input = input("\ntodo > ").strip()
        if not user_input:
            continue
            
        parts = user_input.split(" ", 1)
        command = parts[0].lower()
        
        
        def display_tasks():
            tasks = operations.print_tasks()
            if not tasks:
                print("\n To-Do List is empty.")
                return
            print("\n--- Current Tasks ---")
            for i, task in enumerate(tasks, start=1):
                print(f" {i}. {task}")
        
        if command == "add":
            if len(parts) < 2:
                print("Error: Please specify what to add. Example: add Buy groceries")
                continue
            new_task = parts[1]
            operations.add_task(new_task)
            print("New Task Added.")
            
        elif command == "list":
                display_tasks()
            
        elif command == "remove":
            if len(parts) < 2:
                print("Error: Specify a task number to remove. Example: remove 1")
                continue
            
            new_task = parts[1]
            if new_task.isdigit():
                index = int(new_task) - 1
                if operations.remove_task(index):
                    print("Task Removed.")
                else:
                    print("Error: Invalid task number.")
        elif command == "exit":
            print("Session closed.")
            break
            
        else:
            print(f"Unknown command: '{command}'. Use add, remove, list, or exit.")

if __name__ == "__main__":
    main()