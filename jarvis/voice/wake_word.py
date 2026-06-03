import re

WAKE_WORDS = [
    "hey jarvis",
    "jarvis"
]


from rapidfuzz import fuzz

def detect_wake_word(text):

    text = text.lower()

    score = fuzz.ratio(
        text,
        "hey jarvis"
    )

    return score > 75


def remove_wake_word(text):

    text = text.lower()

    for wake_word in WAKE_WORDS:

        text = text.replace(
            wake_word,
            ""
        )

    # Remove punctuation
    text = re.sub(
        r"[^\w\s]",
        "",
        text
    )

    return text.strip()