from core.tool_registry import register_tool

from tools.monitor_tool import (
    get_cpu_usage,
    get_ram_usage
)

from vision.vision_manager import (
    analyze_screen
)

from desktop.desktop_manager import (
    execute_desktop_action
)

register_tool(
    "desktop_action",
    execute_desktop_action
)


register_tool(
    "get_cpu_usage",
    get_cpu_usage
)

register_tool(
    "get_ram_usage",
    get_ram_usage
)

register_tool(
    "analyze_screen",
    analyze_screen
)