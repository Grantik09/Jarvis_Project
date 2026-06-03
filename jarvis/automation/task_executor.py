from agents.agent_manager import (
    execute_agent
)

from automation.execution_memory import (
    add_execution
)


def execute_plan(plan):

    lines = plan.split("\n")

    results = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        print(f"Executing: {line}")

        result = execute_agent(line)

        add_execution(line, result)

        results.append(
            f"{line}\n{result}\n"
        )

    return "\n".join(results)