queue = []


def add_to_queue(task):
    queue.append(task.copy())


def process_next():
    if not queue:
        print("Queue is empty!")
        return None

    task = queue.pop(0)
    print(f"Processing: {task['name']}")
    return task


def show_queue():
    if not queue:
        print("Queue is empty!")
        return

    for task in queue:
        print(f"{task['id']} - {task['name']}")