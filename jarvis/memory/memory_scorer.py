def score_memory(text):

    score = 0

    keywords = [

        "favorite",

        "goal",

        "project",

        "always",

        "never",

        "important",

        "prefer"
    ]

    for keyword in keywords:

        if keyword in text.lower():

            score += 1

    return score