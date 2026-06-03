from agents.base_agent import BaseAgent


research_agent = BaseAgent(

    name="Research Agent",

    system_prompt="""
    You are a professional research AI.

    Your job:
    - summarize information
    - explain concepts
    - provide accurate analysis
    - organize findings clearly
    """
)