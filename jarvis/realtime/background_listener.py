from voice.speech_to_text import listen
from voice.wake_word import (
    detect_wake_word
)

from realtime.task_queue import (
    add_task
)

from realtime.event_system import (
    emit_event
)


def run_listener():

    while True:

        text = listen()

        if text == "":
            continue

        emit_event(
            f"Heard: {text}"
        )

        if detect_wake_word(text):

            add_task("activate")

            emit_event(
                "Wake word detected"
            )