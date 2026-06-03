import threading

current_state = "idle"
state_lock = threading.Lock()


def set_state(state):
    global current_state
    with state_lock:
        current_state = state


def get_state():
    with state_lock:
        return current_state