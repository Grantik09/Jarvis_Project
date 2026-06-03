from datetime import datetime


def build_report(
    goal,
    result
):

    report = f"""

GOAL

{goal}

RESULT

{result}

TIME

{datetime.now()}
"""

    return report