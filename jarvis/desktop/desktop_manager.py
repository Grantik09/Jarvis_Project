from desktop.mouse_controller import (
    move_mouse,
    left_click
)

from desktop.keyboard_controller import (
    type_text,
    press_enter
)

from desktop.window_controller import (
    focus_window
)


def execute_desktop_action(
    action,
    value=None
):

    if action == "click":

        left_click()

        return "Clicked"

    if action == "type":

        type_text(value)

        return f"Typed {value}"

    if action == "focus":

        success = focus_window(
            value
        )

        if success:

            return f"Focused {value}"

        return "Window not found"