import pyautogui


def type_text(text):

    pyautogui.write(
        text,
        interval=0.02
    )


def press_enter():

    pyautogui.press("enter")