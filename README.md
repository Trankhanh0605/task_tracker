- All the code needed is include in `track.py`
- scratch folder is just the boilerplate and experience code, nothing special about it

# Here are some guidelines to run the code 
Assume that in your machine has install python3 and create a virtual environment through this command
```python
python3 -m venv .venv
```

## 1. Adding new task
```python
python3 track.py add --task "Any task you want" 
```

By default, when creating a new task, it will be todo status, if you want to change the status, check the section Mark in-progress (7) and Mark done (8)

## 2. Update task with specific id
```python
 python3 track.py update --task_id <id> --task "Any task"
```

## 3. Delete task with specific id
```python
python3 track.py delete --task_id <id> 
```

**Note1:** If the task does not exist, the message "Your desired remove task is not in the list" will be printed to the terminal
**Note2:** If the data is empty, and you want to delete, the message "Can not remove from empty lists" will be printed to the terminal

## 4. List all the tasks
```python
python3 track.py list
```

## 5. List in-progress tasks
```python
python3 track.py list --status "in-progress"
```

## 6. List done tasks
```python
python3 track.py list --status "done"
```

## 7. Mark-in-progress
```python
python3 track.py mark-in-progress --task_id <id>
```

## 8. Mark done: 
```python
python3 track.py mark-done --task_id <id>
```