from core.brain import ask_jarvis


def create_plan(goal):

    prompt = f"""
    Break this task into
    clear numbered steps.

    TASK:
    {goal}

    Keep steps short.
    """

    result = ask_jarvis(prompt)

    return result