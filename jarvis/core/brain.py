import requests

from memory.conversation_memory import (
    add_message,
    get_history
)

from memory.semantic_memory import (
    get_relevant_context
)

from knowledge.rag_manager import (
    get_context
)

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "phi3"


SYSTEM_PROMPT = """
You are Jarvis.

You are intelligent, concise,
helpful, professional,
and slightly futuristic.

Keep responses conversational.
"""


def build_prompt(user_input):

    # ====================================
    # CONVERSATION HISTORY
    # ====================================

    history = get_history()

    # ====================================
    # SEMANTIC MEMORY
    # ====================================

    memory_context = get_relevant_context(
        user_input
    )

    rag_context = get_context(
        user_input
    )
    
    
    # ====================================
    # START PROMPT
    # ====================================

    prompt = SYSTEM_PROMPT + "\n\n"

    # ====================================
    # RELEVANT MEMORY
    # ====================================

    if memory_context:

        prompt += f"""
    Relevant Memory:

    {memory_context}

    """
    
    if rag_context:

        prompt += f"""
    Document Context:
    
    {rag_context}
    
    """


    # ====================================
    # CONVERSATION HISTORY
    # ====================================

    for msg in history:

        prompt += (
            f"{msg['role']}: "
            f"{msg['content']}\n"
        )

    # ====================================
    # CURRENT USER INPUT
    # ====================================

    prompt += (
        f"user: {user_input}\n"
        f"assistant:"
    )

    return prompt


def ask_jarvis(user_input):

    prompt = build_prompt(
        user_input
    )

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()[
        "response"
    ]

    # ====================================
    # STORE CONVERSATION
    # ====================================

    add_message(
        "user",
        user_input
    )

    add_message(
        "assistant",
        result
    )

    return result