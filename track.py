import argparse
import json
from datetime import datetime

filename="tasks.json"

class BreakContext(Exception):
  pass

parser=argparse.ArgumentParser() 
# Open file to get the last ID +1

with open(filename, "r+") as file: 
  data=json.load(file)
  
  if data is None: 
    new_id=1
  else: 
    new_id=data["tasks"][-1]["id"]+1
  
  parser.add_argument("crud_method", type=str)
  parser.add_argument("task_id", type=int, default=new_id-1)
  parser.add_argument("task", type=str, default=)
  
  args_list=parser.parse_args()
  
  if args_list.crud_method is None and args_list.task is None:
    raise BreakContext
  
  new_task={
    "id": new_id,
    "description": str(args_list.task), 
    "status": "todo", 
    "createdAt": str(datetime.now().isoformat()), 
    "updateAt": "",
  }
  
  # Add a task
  if args_list.crud_method == "add": 
    data["tasks"].append(new_task)
    
  # Update
  elif args_list.crud_method =="update":
    data["tasks"][args_list.task_id-1]["description"]=str(args_list.task)
    data["tasks"][args_list.task_id-1]["updateAt"]=datetime.now().isoformat()
    
  # Delete
  elif args_list.crud_method=="delete": 
    tasks=data["tasks"]
    for i, entry in enumerate(tasks): 
      if entry["id"]==(args_list.task_id-1): 
        del tasks[i]
        break
  
  file.seek(0)
  json.dump(data, file, indent=2)
  file.truncate()
  
file.close()

# Print the latest file
with open(filename, "r") as printfile:
  printdata=json.load(printfile)
print(json.dumps(data, indent=2))
  
  
