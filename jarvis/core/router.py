from pydoc import text
import re

from jarvis.commander.commander import run_goal
from tools.tool_manager import execute_tool

from memory.memory import (
    save_memory,
    get_memory
)

from memory.semantic_memory import (
    store_memory,
    search_memory
)

from knowledge.knowledge_manager import (
    index_pdf
)


def handle_command(text):

    text = text.lower().strip()

    # =========================
    # TOOL EXECUTION
    # =========================

    tool_response = execute_tool(text)

    if tool_response:
        return tool_response
    
    # =========================
    # PDF INDEXING
    # =========================

    if text.startswith("index pdf"):
    
        path = (
            text
            .replace("index pdf", "")
            .strip()
        )
    
        return index_pdf(path)
    
    # =========================
    # GOAL EXECUTION
    # =========================
    
    if text.startswith("goal"):
    
        goal = (
            text
            .replace("goal", "")
            .strip()
        )
    
        return run_goal(goal)

    # =========================
    # SAVE MEMORY
    # =========================

    if "remember" in text:

        match = re.search(
            r"remember(?: that)? (.*) is (.*)",
            text
        )

        if match:
        
            key = match.group(1).strip()
            value = match.group(2).strip()
    
            # NORMAL MEMORY
            save_memory(key, value)
    
            # SEMANTIC MEMORY
            store_memory(f"{key} is {value}")
    
            return f"I will remember that {key} is {value}"
    
    
    # =========================
    # RETRIEVE MEMORY
    # =========================

    if "what is my" in text:

        key = (
            text
            .replace("what is my", "")
            .replace("?", "")
            .strip()
        )

        # NORMAL MEMORY
        value = get_memory(key)

        if value:

            return (
                f"Your {key} is {value}"
            )

        # SEMANTIC MEMORY
        semantic_results = search_memory(key)

        if semantic_results:

            return semantic_results[0]

        return "I don't know yet."

    return None

    