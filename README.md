Task Manager (Stack & Queue)

A simple command-line task manager written in Python. The project demonstrates how two classic data structures, a stack and a queue, can be used in a real application.

The stack (LIFO: last in, first out) powers the undo feature and the task history.
The queue (FIFO: first in, first out) lets you line up tasks and complete them in the order they were added.
Features
Add, update, and remove tasks
View all tasks with their ID, name, and status
Add tasks to a processing queue
Complete the next task in the queue (its status changes to Completed)
Undo the most recently added task
View task history
View the current queue
Project Structure
LinkedListPY/
├── main.py          # Entry point: runs the program loop and handles user input
├── menu.py          # Displays the main menu
├── tasks.py         # Task list and task operations (add, update, remove, find, show)
├── stack.py         # Stack used for undo and history
├── task_queue.py    # Queue used to process tasks in order
└── README.md

Note: The queue file is named task_queue.py instead of queue.py to avoid a conflict with Python's built-in queue module.

Requirements
Python 3.8 or newer
No external libraries are needed
How to Run
Download or clone the project and place all files in the same folder.
Open a terminal in that folder.
Run:
bash
python main.py
Menu Options
Option	Action	Description
1	Add task	Creates a new task with the status Pending
2	Update task	Changes the name of an existing task by its ID
3	Remove task	Deletes a task by its ID
4	Show all tasks	Prints every task with its ID, name, and status
5	Add task to queue	Puts an existing task at the end of the queue
6	Complete next task	Takes the first task from the queue and marks it Completed
7	Undo	Removes the most recently added task
8	Task history	Shows the tasks stored in the stack
9	Show queue	Shows all tasks currently waiting in the queue
0	Exit	Closes the program
Example Session
1. Add task
2. Update task
...
0. Exit

Choose an option: 1
Task name: Buy groceries
Task added successfully!

Choose an option: 5
Task ID: 1
Task added to queue!

Choose an option: 6
Processing: Buy groceries
How It Works
Tasks

Each task is stored as a dictionary:

python
{
    "id": 1,
    "name": "Buy groceries",
    "status": "Pending"
}

IDs are assigned automatically and increase with every new task.

Stack (Undo)

Every time a task is added, a copy of it is pushed onto the stack. When you choose Undo, the last task is popped from the stack and removed from the task list. If that task was already deleted manually, the program lets you know.

Queue (Processing Order)

Tasks added to the queue are processed in the order they arrive. Choosing Complete next task removes the first task from the queue and updates its status to Completed in the main task list.

Possible Improvements
Save tasks to a file so they are not lost when the program closes
Add input validation for non-numeric IDs
Add task priorities and due dates
Rebuild the stack and queue using a linked list
Author

Created by Taleh as a learning project about data structures in Python.
