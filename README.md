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

## 2. Update task with specific id
```python
 python3 track.py update --task_id <id> --task "Any task"
```

## 3. Delete task with specific id
