from agents.planner_agent import (
    planner_agent
)

from agents.coding_agent import (
    coding_agent
)

from agents.research_agent import (
    research_agent
)

from agents.vision_agent import (
    vision_agent
)

from agents.security_agent import (
    security_agent
)

from core.tool_registry import (
    get_tool
)


def execute_agent(task):

    # ====================================
    # PLANNER DECISION
    # ====================================

    decision = planner_agent.run(task)

    decision = decision.lower()

    print("Planner chose:", decision)

    # ====================================
    # SELECT AGENT
    # ====================================

    if "coding" in decision:

        agent = coding_agent

    elif "vision" in decision:

        agent = vision_agent

    elif "security" in decision:

        agent = security_agent

    else:

        agent = research_agent

    # ====================================
    # RUN AGENT
    # ====================================

    response = agent.run(task)

    print("Agent response:", response)

    # ====================================
    # TOOL EXECUTION
    # ====================================

    if response.startswith(
        "USE_TOOL:"
    ):

        tool_name = (
            response
            .replace(
                "USE_TOOL:",
                ""
            )
            .strip()
        )

        print(
            "Using tool:",
            tool_name
        )

        tool = get_tool(
            tool_name
        )

        if tool:

            try:

                result = tool()

                print(
                    "Tool result:",
                    result
                )

                followup = f"""
Tool Result:

{result}

Explain this result
to the user.
"""

                return agent.run(
                    followup
                )

            except Exception as e:

                return (
                    f"Tool execution failed: {e}"
                )

        return "Tool not found."

    # ====================================
    # NORMAL RESPONSE
    # ====================================

    return response