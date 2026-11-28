import tasks
import stack
import task_queue
from menu import showMenu


while True:
    showMenu()
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Task name: ")
        tasks.addTask(name)

    elif choice == "2":
        taskID = int(input("Task ID: "))
        newName = input("New name: ")
        tasks.updateTask(taskID, newName)

    elif choice == "3":
        taskID = int(input("Task ID: "))
        tasks.removeTask(taskID)

    elif choice == "4":
        tasks.showTasks()

    elif choice == "5":
        taskID = int(input("Task ID: "))
        task = tasks.findTask(taskID)
        if task:
            task_queue.add_to_queue(task)
            print("Task added to queue!")
        else:
            print("Task not found!")

    elif choice == "6":
        doneTask = task_queue.process_next()
        if doneTask:
            task = tasks.findTask(doneTask["id"])
            if task:
                task["status"] = "Completed"

    elif choice == "7":
        stack.undo(tasks.tasks)

    elif choice == "8":
        if not stack.stack:
            print("History is empty!")
        else:
            for task in stack.stack:
                print(f"{task['id']} - {task['name']}")

    elif choice == "9":
        task_queue.show_queue()

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")