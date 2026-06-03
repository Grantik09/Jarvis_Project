import os


def list_files(path="."):

    try:

        files = os.listdir(path)

        return "\n".join(files)

    except Exception as e:

        return str(e)