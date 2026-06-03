import sounddevice as sd
from scipy.io.wavfile import write
import subprocess
import re
import os
import numpy as np

SAMPLE_RATE = 16000
DURATION = 5


def clean_output(text):

    # Remove timestamps
    text = re.sub(
        r"\[.*?\]",
        "",
        text
    )

    # Remove extra spaces/newlines
    text = text.strip()

    return text.lower()


def listen():

    print("Listening...")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype='int16'
    )

    sd.wait()
    
    data = audio.flatten().astype("float32")
    
    # Debug: show audio volume BEFORE amplification
    max_val_before = max(abs(data)) if len(data) > 0 else 0
    print(f"Audio level (before): {max_val_before:.2f}")
    
    # Amplify audio - boost quiet signals
    # This helps Whisper detect voice better
    amplification_factor = 5.0
    data = data * amplification_factor
    
    # Clip to prevent overflow
    data = np.clip(data, -32768, 32767)
    
    # Convert back to int16
    data = data.astype("int16")
    
    max_val_after = max(abs(data)) if len(data) > 0 else 0
    print(f"Audio level (after): {max_val_after:.2f}")

    current_dir = os.path.dirname(__file__)

    temp_path = os.path.join(
        current_dir,
        "temp.wav"
    )

    write(
        temp_path,
        SAMPLE_RATE,
        data
    )

    whisper_path = os.path.abspath(
        os.path.join(
            current_dir,
            "../../whisper.cpp/build/bin/Release/whisper-cli.exe"
        )
    )

    model_path = os.path.abspath(
        os.path.join(
            current_dir,
            #"../../whisper.cpp/models/ggml-small.en.bin"
            "../../whisper.cpp/models/ggml-base.en.bin"
        )
    )

    result = subprocess.run(
        [
            whisper_path,
            "-m",
            model_path,
            "-f",
            temp_path,
            "-nt"
        ],
        capture_output=True,
        text=True
    )

    output = clean_output(result.stdout)
    
    print("You said:", output)

    return output


# --- Demo helpers ---
import webbrowser
import urllib.parse


def listen_text(prompt: str = "Type command: ") -> str:
    """Prompt for typed input (demo mode) and return cleaned text."""
    try:
        text = input(prompt)
    except EOFError:
        return ""
    return clean_output(text)


def execute_command(text: str) -> bool:
    """Simple command mapping for demo purposes. Returns True if a known command was executed."""
    t = (text or "").lower().strip()
    if not t:
        print("No command provided.")
        return False

    # Open common sites
    if "open google" in t or t == "google":
        webbrowser.open("https://www.google.com")
        print("Opening Google")
        return True
    if "open youtube" in t or "youtube" in t:
        webbrowser.open("https://www.youtube.com")
        print("Opening YouTube")
        return True
    if "open github" in t or "github" in t:
        webbrowser.open("https://github.com")
        print("Opening GitHub")
        return True

    # Search web: 'search cats'
    if t.startswith("search "):
        q = urllib.parse.quote_plus(t[len("search "):])
        webbrowser.open(f"https://www.google.com/search?q={q}")
        print(f"Searching web for: {t[len('search '):]}")
        return True

    # Time
    if "time" in t or "what time" in t:
        import datetime
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Current time: {now}")
        return True

    # Exit
    if t in ("exit", "quit", "stop"):
        print("Exiting demo mode.")
        return True

    print("Command not recognized (demo).")
    return False


if __name__ == '__main__':
    print("Jarvis demo - type mode for testing commands")
    mode = input("Mode (type/voice) [type]: ").strip().lower() or "type"
    if mode == "type":
        while True:
            cmd = listen_text()
            if not cmd:
                break
            if cmd.lower() in ("exit", "quit"):
                break
            execute_command(cmd)
    else:
        spoken = listen()
        if spoken:
            execute_command(spoken)
