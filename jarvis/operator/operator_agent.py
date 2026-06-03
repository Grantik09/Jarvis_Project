from core.brain import (
    ask_jarvis
)


def create_action_plan(
    goal
):

    prompt = f"""
    Break task into actions.

    Goal:

    {goal}
    """

    return ask_jarvis(prompt)