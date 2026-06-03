from voice.speech_to_text import listen
from voice.text_to_speech import speak
from voice.wake_word import detect_wake_word

from core.router import handle_command

from agents.agent_manager import execute_agent

from automation.workflow_manager import run_workflow

import threading

from realtime.background_listener import (
    run_listener
)

from realtime.realtime_manager import (
    process_tasks
)

from realtime.state_manager import (
    set_state
)

from memory.memory_manager import (
    process_memory
)

# CHANGE THIS TO YOUR ACTUAL LEARNING MODULE
from learning.learning_manager import (
    learn
)

# ====================================
# STARTUP
# ====================================

speak("Jarvis initialized.")

# ====================================
# START BACKGROUND THREADS
# ====================================

listener_thread = threading.Thread(
    target=run_listener,
    daemon=True
)

processor_thread = threading.Thread(
    target=process_tasks,
    daemon=True
)

listener_thread.start()
processor_thread.start()

# ====================================
# MAIN LOOP
# ====================================

while True:

    set_state("idle")

    # =================================
    # LISTEN FOR WAKE WORD
    # =================================

    text = listen()

    if not text:
        continue

    text = text.lower().strip()

    print("You said:", text)

    # =================================
    # EXIT
    # =================================

    if "exit" in text:

        set_state("speaking")

        speak("Goodbye.")

        break

    # =================================
    # WAKE WORD
    # =================================

    if detect_wake_word(text):

        set_state("listening")

        speak("Yes?")

        # =============================
        # LISTEN FOR COMMAND
        # =============================

        command = listen()

        if not command:
            continue

        command = command.lower().strip()

        print("Command:", command)

        # =============================
        # MEMORY PROCESSING
        # =============================

        process_memory(command)

        # =============================
        # LEARNING
        # =============================

        learn(command)

        # =============================
        # WORKFLOW
        # =============================

        if "workflow" in command:

            goal = (
                command
                .replace("workflow", "")
                .strip()
            )

            set_state("executing")

            speak("Starting workflow.")

            result = run_workflow(goal)

            set_state("speaking")

            speak(result)

            continue

        # =============================
        # TOOL ROUTER
        # =============================

        set_state("executing")

        command_response = handle_command(
            command
        )

        if command_response:

            set_state("speaking")

            speak(command_response)

            continue

        # =============================
        # AI AGENT
        # =============================

        set_state("thinking")

        response = execute_agent(
            command
        )

        set_state("speaking")

        speak(response)