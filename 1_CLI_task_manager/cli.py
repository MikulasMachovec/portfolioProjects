from storage import load_tasks, save_tasks
from task import Task

def menu():
    """Return main menu options"""
    return (
    "Select an action:\n"
    "   1 - Add task\n"
    "   2 - List tasks\n"
    "   3 - Complete task\n"
    "   4 - Delete task\n"
    "   5 - Exit"
    )
    
class UserInput:
    
    def user_choice_input():
        """Method for reading menu choice from user"""
        return input("Menu option: ")
    
    def add_task(tasks):
        title = input("Task title: ")
        task_id = max([t.id for t in tasks], default=0) + 1
        tasks.append(Task(task_id, title))

    def list_tasks(tasks):
        for task in tasks:
            status = "✓" if task.complete else " "
            print(f"[{status}] {task.id} {task.title}")

    def complete_task(tasks):
        task_id = int(input("Task ID: "))

        for task in tasks: 
            if task.id == task_id:
                task.complete = True
                break

    def delete_task(tasks):
        task_id = int(input("Task ID: "))
        tasks[:] = [t for t in tasks if t.id != task_id]




    
def run_cli():
    tasks = load_tasks()
    
    is_runnung = True
    while is_runnung:
        print(menu())
        menu_choice = UserInput.user_choice_input()
        match menu_choice:
            case "1":
                # add task
                UserInput.add_task(tasks)
            case "2":
                # print all tasks
                UserInput.list_tasks(tasks)
            case "3":
                # Update task as complete
                UserInput.complete_task(tasks)
            case "4":
                # delete taks
                UserInput.delete_task(tasks)
                print("Deleted")
            case "5":
                save_tasks(tasks)
                print("Exiting...")
                is_runnung = False
            case _ : 
                print("Not a correct choice, try again")


    