import json
from dataclasses import asdict
from task import Task

FILE_NAME = "tasks.json"

def load_tasks():
    try:
      with open(FILE_NAME) as f:
         data = json.load(f)
         return [Task(**item) for item in data]
    except FileNotFoundError:
      return []

def save_tasks(tasks):
   with open(FILE_NAME, "w") as f:
      json.dump([asdict(t) for t in tasks], f, indent=2)