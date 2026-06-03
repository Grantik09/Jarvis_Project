from core.brain import ask_jarvis
from core.tool_registry import list_tools


class BaseAgent:

    def __init__(
        self,
        name,
        system_prompt
    ):
        self.name = name
        self.system_prompt = system_prompt

    def run(self, task):

        tools = list_tools()

        prompt = f"""
        {self.system_prompt}

        Available Tools:

        {tools}

        TASK:
        {task}

        If a tool is needed respond ONLY:

        USE_TOOL:tool_name

        Otherwise answer normally.
        """

        return ask_jarvis(prompt)