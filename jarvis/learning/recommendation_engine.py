from learning.habit_detector import (
    top_commands
)


def get_recommendation():

    commands = top_commands()

    if not commands:

        return None

    command = commands[0][0]

    return (
        f"You often use "
        f"'{command}'"
    )