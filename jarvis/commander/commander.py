from commander.planner import (
    create_plan
)

from commander.executor import (
    execute_goal
)

from commander.verifier import (
    verify_result
)

from commander.report_builder import (
    build_report
)


def run_goal(goal):

    plan = create_plan(
        goal
    )

    result = execute_goal(
        goal
    )

    success = verify_result(
        result
    )

    report = build_report(
        goal,
        result
    )

    return report