import argparse
import json
from datetime import datetime
from collections import defaultdict

filename="tasks.json"

parser=argparse.ArgumentParser() 
# Open file to get the last ID +1

with open(filename, "r+") as file: 
  data=json.load(file)
  
  tasks=data["tasks"]
  if len(data["tasks"])==0: 
    new_id=1
  else: 
    new_id=tasks[-1]["id"]+1
  
  parser.add_argument("crud_method", type=str)
  parser.add_argument("--task_id", type=int, default=new_id-1)
  parser.add_argument("--task", type=str)
  parser.add_argument("--status", type=str)
  
  args_list=parser.parse_args()
  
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
    
    if len(tasks)==0: 
      print("Can not remove from empty list")
    else: 
      flag=False
      for i, entry in enumerate(tasks): 
        if entry["id"]==(args_list.task_id): 
          flag=True
          for j in range(i,len(tasks)): 
            tasks[j]["id"]-=1
          
          del tasks[i]
          break
      
      if flag is False: 
        print("Your desired remove task is not in the list")
      
  # Mark
  elif args_list.crud_method == "mark-in-progress": 
    data["tasks"][args_list.task_id-1]["status"]="in-progress"
    data["tasks"][args_list.task_id-1]["updateAt"]=datetime.now().isoformat()
    
  elif args_list.crud_method == "mark-done": 
      data["tasks"][args_list.task_id-1]["status"]="done"
      data["tasks"][args_list.task_id-1]["updateAt"]=datetime.now().isoformat()
  
  # Filter
  elif args_list.crud_method=="list": 
    if args_list.status is None: 
      print(json.dumps(data, indent=2))
    
    else: 
      printdata=defaultdict(list)
      
      if args_list.status == "done": 
        temp=0
        for i, value in enumerate(data["tasks"]):
          if value["status"]=="done": 
            temp+=1
            printdata[str(temp)].append(data["tasks"][i])
        
      elif args_list.status=="in-progress": 
        temp=0
        for i, value in enumerate(data["tasks"]):
          if value["status"]=="in-progress": 
            temp+=1
            printdata[str(temp)].append(data["tasks"][i])
        
      print(json.dumps(printdata, indent=2))
      
  file.seek(0)
  json.dump(data, file, indent=2)
  file.truncate()
  
file.close()