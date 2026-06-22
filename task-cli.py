import datetime, json, sys


def main():
    if len(sys.argv) == 1:
        sys.exit("Usage: task-cli [add, update, delete, list, mark-(status)]")

    # Calls list function
    elif sys.argv[1] == "list":
        available_tasks_status = ["done", "todo", "in-progress"]

        # How many command were written after list
        arguments_list = sys.argv[2:]          

        # Checks which type of list to print
        if len(arguments_list) == 0:
            list_tasks()
        elif len(arguments_list) > 1:
            sys.exit("Please, enter valid command after list")
        elif arguments_list[0] in available_tasks_status:
            list_tasks(arguments_list[0])
        else:
            sys.exit("Please, enter valid command after list: [todo, in-progress, done]")

    # Calls add_task function
    elif sys.argv[1] == "add":
        # Everything after "add" consideres as task description 
        task = " ".join(sys.argv[2:])
        if not task:
            sys.exit("Please add description for the task")
        
        add_task(task)

    # Updates task's description
    elif sys.argv[1] == "update":
        # Checks if there is ID after "update"
        try:
            if not sys.argv[2].isdigit():
                sys.exit("Enter task's ID after 'update' command")
            else:
                id = sys.argv[2]
        except IndexError:
            sys.exit("Enter task's ID after 'update' command")

        # Checks if there is new description
        new_task = " ".join(sys.argv[3:])
        if not new_task:
            sys.exit("Enter new description for task")

        update_task(id, new_task)

    # Delete task by its ID
    elif sys.argv[1] == "delete":

        # Checks if there is only ID after "delete"
        arguments_list = sys.argv[2:]
        if len(arguments_list) != 1:
            sys.exit("Enter task's ID after 'delete'")
        elif not sys.argv[2].isdigit():
            sys.exit("Enter task's ID after 'delete'")
        else:
            task_id = sys.argv[2]
        
        delete_task(task_id)

    # Changes task's status
    elif sys.argv[1].startswith("mark-"):
        if len(sys.argv[2:]) != 1:
            sys.exit("Enter task's ID after 'delete'")
        elif not sys.argv[2].isdigit():
            sys.exit("Enter task's ID after 'delete'")

        id = sys.argv[2]
        new_status = sys.argv[1]

        change_status(id, new_status)

    
    else:
        sys.exit("Usage: task-cli [add, update, delete, list, mark-(status)]")


# Return all tasks from json file
def load_tasks():
    try:
        with open("todo.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


# Writes tasks. Creates json file if doesn't exists
def save_tasks(tasks):
    with open("todo.json", "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)


# Adds new task by title and save it in json file
def add_task(title):
    tasks = load_tasks()
    time_now = datetime.datetime.now()

    # Defines id of current task
    if not tasks:
        new_index = 1
    else:
        indeces = []
        for i in tasks:
            indeces.append(int(i))
        new_index = max(indeces) + 1

    # Add new task 
    tasks[str(new_index)] = {
        "description": title,
        "status": "todo",
        "createdAt": time_now.strftime("%x %X"),
        "updatedAt": None
    }

    print(f"Task added successfully (ID: {new_index})")
    save_tasks(tasks)


# Changes task's description
def update_task(id, new_title):
    tasks = load_tasks()
    time_now = datetime.datetime.now()

    try:
        tasks[str(id)]["description"] = new_title
        tasks[str(id)]["updatedAt"] = time_now.strftime("%x %X")
    except KeyError:
        sys.exit("Couldn't find this task")
    
    save_tasks(tasks)


# Delete task by its id
def delete_task(id):
    tasks = load_tasks()
    try:
        tasks.pop(str(id))
    except KeyError:
        sys.exit("Task not found")

    save_tasks(tasks)


# Changes task's status
def change_status(id, new_status):
    tasks = load_tasks()
    time_now = datetime.datetime.now()

    # Available statuses
    status_dict = {
        "mark-in-progress": "in-progress",
        "mark-done": "done",
        "mark-todo": "todo"
    }

    # Checks new status and available statuses
    if not new_status in status_dict:
        sys.exit("Please, enter valid status. Available commands: mark-in-progress, mark-done, mark-todo")

    # Rewrites task
    try:
        tasks[str(id)]["status"] = status_dict[new_status]
        tasks[str(id)]["updatedAt"] = time_now.strftime("%x %X")
    except KeyError:
        sys.exit("Please, enter correct ID")

    save_tasks(tasks)


# List all tasks by default
def list_tasks(status=False):
    tasks = load_tasks()

    if not tasks:
        sys.exit("No tasks")

    for task_number, (id, task) in enumerate(tasks.items(), start=1):
        if task["status"] == status:
            print(f"#{task_number}. Description: {task["description"]}. Status: {task["status"]}. ID: {id}. Created at {task["createdAt"]}")
        elif not status:
            print(f"#{task_number}. Description: {task["description"]}. Status: {task["status"]}. ID: {id}. Created at {task["createdAt"]}")
        else:
            continue
        

if __name__ == "__main__":
    main()