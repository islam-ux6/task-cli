# task-cli

A simple Command Line Interface Task Manager to track and manage your tasks.

## Usage

Available commands: add, update, delete, mark-(in-progress, todo, done), list (done, todo, in-progress)

### Add
Add command needs only the description of a task after it. The task will be created with a unique ID and saved in a JSON file.
Example of add: `python task-cli.py add "Buy groceries"`

### Update
Update requires an ID and a new description when called.
Example of update: `python task-cli.py update 1 "Buy groceries and cook dinner"`

### Delete
Delete command requires only the ID of an existing task.
Example of delete: `python task-cli.py delete 1`

### Mark-
Mark- command requires one of the available options (in-progress, done, todo) and the ID of a task.
Example of mark-: `python task-cli.py mark-in-progress 1`

### List
List command is used for listing tasks. By default, it lists all tasks. It has additional parameters to filter (in-progress, done, todo).
Example of list: 
```bash
python task-cli.py list 
python task-cli.py list done
```
[GitHub Project](https://roadmap.sh/projects/task-tracker)
