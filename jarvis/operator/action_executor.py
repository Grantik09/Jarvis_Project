import pyautogui


def click(x, y):

    pyautogui.click(x, y)


def write(text):

    pyautogui.write(
        text,
        interval=0.02
    )


def enter():

    pyautogui.press(
        "enter"
    )