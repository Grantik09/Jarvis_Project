import customtkinter as ctk

import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "jarvis"
        )
    )
)

from realtime.state_manager import get_state

class JarvisOrb:

    def __init__(self):

        self.root = ctk.CTk()

        self.root.geometry("250x250")

        self.root.title("Jarvis")

        self.label = ctk.CTkLabel(
            self.root,
            text="IDLE",
            font=("Arial", 24)
        )

        self.label.pack(expand=True)

        # 🔥 START AUTO SYNC LOOP
        self.sync_state()


    def update_state(self, state):

        self.label.configure(
            text=state.upper()
        )


    # 🔥 NEW FUNCTION (IMPORTANT)
    def sync_state(self):

        state = get_state()

        self.update_state(state)

        # repeat every 500ms
        self.root.after(
            500,
            self.sync_state
        )


    def run(self):

        self.root.mainloop()