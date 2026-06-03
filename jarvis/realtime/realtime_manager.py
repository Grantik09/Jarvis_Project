from realtime.task_queue import (
    get_next_task
)

from realtime.event_system import (
    emit_event
)

from realtime.state_manager import (
    set_state
)


def process_tasks():

    while True:

        task = get_next_task()

        if task:

            set_state("executing")

            emit_event(
                f"Executing {task}"
            )

            print(task)

            set_state("idle")