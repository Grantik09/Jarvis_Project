def is_duplicate(
    text,
    existing_memories
):

    text = text.lower()

    for memory in existing_memories:

        if memory.lower() == text:

            return True

    return False