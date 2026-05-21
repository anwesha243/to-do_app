from src.storage import load_tasks, save_tasks

def print_tasks():
    return load_tasks()

def add_task(task):
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    
def remove_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        removed_task = tasks.pop(index)
        save_tasks(tasks)
        return removed_task
    else:
        return None