from automation.task_planner import (
    create_plan
)

from automation.task_executor import (
    execute_plan
)


def run_workflow(goal):

    print("Creating plan...")

    plan = create_plan(goal)

    print(plan)

    print("Executing plan...")

    results = execute_plan(plan)

    return results