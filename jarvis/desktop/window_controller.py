import pygetwindow as gw


def get_windows():

    return gw.getAllTitles()


def focus_window(title):

    windows = gw.getWindowsWithTitle(
        title
    )

    if windows:

        windows[0].activate()

        return True

    return False