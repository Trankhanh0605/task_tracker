# Print the latest file
with open(filename, "r") as printfile:
  printdata=json.load(printfile)
print(json.dumps(data, indent=2))