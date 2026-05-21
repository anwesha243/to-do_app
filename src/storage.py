import os

file_path = "to-do_app/data/tasks.txt"

def load_tasks():
    #loads the tasks from the file and returns them as a list
    
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r") as file:
        return [line.strip() for line in file if line.strip()]
    
        
def save_tasks(tasks):
    os.makedirs(os.path.dirname(file_path), exist_ok = True)
    with open(file_path, "w") as file:
        for task in tasks:
            file.write(f"{task}\n")