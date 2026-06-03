import pyautogui


def move_mouse(x, y):

    pyautogui.moveTo(
        x,
        y,
        duration=1
    )


def left_click():

    pyautogui.click()


def right_click():

    pyautogui.rightClick()