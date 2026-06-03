from memory.semantic_memory import (
    store_memory
)

from memory.memory_scorer import (
    score_memory
)

IMPORTANT_WORDS = [

    "favorite",

    "prefer",

    "goal",

    "project",

    "remember",

    "always",

    "never",

    "my name",

    "i like"
]


def should_store(text):

    text = text.lower()

    for word in IMPORTANT_WORDS:

        if word in text:
            return True

    return False

def process_memory(text):

    score = score_memory(text)

    if score >= 1:

        store_memory(text)

        return True

    return False