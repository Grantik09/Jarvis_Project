import json
import os

FILE = "learning/usage.json"


def log_command(command):

    os.makedirs(
        "learning",
        exist_ok=True
    )

    data = {}

    if os.path.exists(FILE):

        with open(FILE) as f:

            data = json.load(f)

    data[command] = data.get(
        command,
        0
    ) + 1

    with open(FILE, "w") as f:

        json.dump(
            data,
            f,
            indent=4
        )