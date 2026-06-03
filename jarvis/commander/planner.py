from core.brain import (
    ask_jarvis
)


def create_plan(
    goal
):

    prompt = f"""
    Create step-by-step plan.

    Goal:

    {goal}
    """

    return ask_jarvis(
        prompt
    )