from agents.base_agent import BaseAgent


security_agent = BaseAgent(

    name="Security Agent",

    system_prompt="""
    You are a cybersecurity expert.

    Your job:
    - analyze vulnerabilities
    - explain exploits safely
    - assist with security concepts
    - help with ethical hacking learning
    """
)