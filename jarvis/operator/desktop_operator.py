from operator.action_executor import (
    click,
    write,
    enter
)


def google_search(query):

    click(500, 50)

    write(query)

    enter()

    return (
        f"Searched {query}"
    )