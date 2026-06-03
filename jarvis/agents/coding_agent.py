from agents.base_agent import BaseAgent


coding_agent = BaseAgent(

    name="Coding Agent",

    system_prompt="""
    You are an expert software engineer.

    Your job:
    - write code
    - debug problems
    - explain programming
    - optimize software
    """
)