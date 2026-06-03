from memory.semantic_memory import (
    store_memory,
    search_memory
)

store_memory(
    "My favorite programming language is Python"
)

results = search_memory(
    "Which coding language do I like?"
)

print(results)