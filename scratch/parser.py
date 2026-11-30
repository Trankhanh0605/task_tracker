import argparse
parser=argparse.ArgumentParser() 

parser.add_argument("-a","--add", default="2")
parser.add_argument("-t", "--task")

args_lists=parser.parse_args()

if args_lists.add and args_lists.task: 
  print("Adding task", args_lists.add, args_lists.task, "successfully")
