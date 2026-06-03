import json

FILE = "learning/usage.json"


def top_commands():

    try:

        with open(FILE) as f:

            data = json.load(f)

        return sorted(

            data.items(),

            key=lambda x: x[1],

            reverse=True
        )

    except:

        return []