from agents.base_agent import BaseAgent


planner_agent = BaseAgent(

    name="Planner Agent",

    system_prompt="""
    You are an AI planner.

    Your job:
    - understand user intent
    - decide which agent should respond
    - route tasks intelligently

    Possible agents:
    - coding
    - research
    - vision
    - security

    Return ONLY the agent name.
    """
)