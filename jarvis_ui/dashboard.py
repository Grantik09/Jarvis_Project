import customtkinter as ctk

from system_monitor import (
    get_system_info
)


class Dashboard:

    def __init__(self):

        self.root = ctk.CTk()

        self.root.geometry(
            "1200x700"
        )

        self.root.title(
            "JARVIS"
        )

        self.cpu_label = ctk.CTkLabel(
            self.root,
            text=""
        )

        self.cpu_label.pack()

        self.update()

    def update(self):

        cpu, ram = get_system_info()

        self.cpu_label.configure(

            text=(
                f"CPU: {cpu}%\n"
                f"RAM: {ram}%"
            )
        )

        self.root.after(
            1000,
            self.update
        )

    def run(self):

        self.root.mainloop()