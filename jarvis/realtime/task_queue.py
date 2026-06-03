task_queue = []


def add_task(task):

    task_queue.append(task)


def get_next_task():

    if task_queue:

        return task_queue.pop(0)

    return None