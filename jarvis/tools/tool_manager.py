from tools.system_tool import (
    open_chrome,
    open_notepad,
    open_vscode
)

from tools.browser_tool import (
    open_google,
    open_youtube,
    search_google
)

from tools.monitor_tool import (
    get_cpu_usage,
    get_ram_usage
)

from tools.clipboard_tool import (
    get_clipboard
)

from tools.browser_ai_tool import (
    search_youtube
)

from vision.vision_manager import (
    analyze_screen
)

def execute_tool(command):

    command = command.lower()

    # =========================
    # APPS
    # =========================

    if "open chrome" in command:

        open_chrome()

        return "Opening Chrome"

    if "open notepad" in command:

        open_notepad()

        return "Opening Notepad"

    if "open vscode" in command:

        open_vscode()

        return "Opening VS Code"

    # =========================
    # WEBSITES
    # =========================

    if "open google" in command:

        open_google()

        return "Opening Google"

    if "open youtube" in command:

        open_youtube()

        return "Opening YouTube"

    # =========================
    # SEARCH
    # =========================

    if "search google for" in command:

        query = command.replace(
            "search google for",
            ""
        ).strip()

        search_google(query)

        return f"Searching Google for {query}"



    if "search youtube for" in command:

        query = command.replace(
            "search youtube for",
            ""
        ).strip()

        search_youtube(query)

        return f"Searching YouTube for {query}"
    
    # =========================
    # Analyze Screen
    # =========================

    if "analyze screen" in command:

        result = analyze_screen()

        return result
    
    # =========================
    # SYSTEM INFO
    # =========================

    if "cpu usage" in command:

        cpu = get_cpu_usage()

        return f"CPU usage is {cpu} percent"

    if "ram usage" in command:

        ram = get_ram_usage()

        return f"RAM usage is {ram} percent"

    # =========================
    # CLIPBOARD
    # =========================

    if "clipboard" in command:

        data = get_clipboard()

        return f"Clipboard contains {data}"

    return None

    