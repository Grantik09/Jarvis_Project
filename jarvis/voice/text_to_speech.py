import subprocess
import os
import uuid
from playsound import playsound


def speak(text):

    print("Jarvis:", text)

    current_dir = os.path.dirname(__file__)

    # Create unique filename
    filename = f"{uuid.uuid4()}.wav"

    output_path = os.path.join(
        current_dir,
        filename
    )

    piper_exe = os.path.abspath(
        os.path.join(
            current_dir,
            "../../piper/piper.exe"
        )
    )

    model_path = os.path.abspath(
        os.path.join(
            current_dir,
            "../../piper/en_US-lessac-medium.onnx"
        )
    )

    # Generate speech
    process = subprocess.run(
        [
            piper_exe,
            "--model",
            model_path,
            "--output_file",
            output_path
        ],
        input=text,
        text=True,
        capture_output=True
    )

    print(process.stderr)

    # Play audio
    if os.path.exists(output_path):

        playsound(output_path)

        # Delete after playing
        try:
            os.remove(output_path)

        except Exception:
            pass

    else:

        print("Audio file not generated.")