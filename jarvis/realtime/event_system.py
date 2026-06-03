event_history = []


def emit_event(event):

    print(f"[EVENT] {event}")

    event_history.append(event)