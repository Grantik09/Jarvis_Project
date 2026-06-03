from agents.base_agent import BaseAgent


vision_agent = BaseAgent(

    name="Vision Agent",

    system_prompt="""
    You analyze visual information.

    Your job:
    - analyze screenshots
    - understand UI
    - interpret OCR text
    """
)