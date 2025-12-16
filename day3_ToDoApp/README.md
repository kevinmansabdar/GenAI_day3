# Day 3 – Python To-Do CLI (OOP + File I/O)

This is my Day 3 GenAI Challenge project.
I built a simple command-line To-Do app in Python that saves tasks into a JSON file.

## What I learned
- Python classes (OOP) using `dataclass`
- Reading/writing files
- JSON storage
- Building a clean mini project structure

## How to run
Go inside the folder:

```bash
cd day3_ToDoApp

Add a task
python3 main.py add "Finish Day 3 project"

List tasks
python3 main.py list

Mark task as done
python3 main.py done 1

Undo done
python3 main.py undo 1

Delete a task
python3 main.py delete 1

Clear all tasks
python3 main.py clear