import os
import subprocess
import sys


def main():
    port = int(os.environ.get("PORT", "8501"))
    cmd = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "BotUI.py",
        "--server.headless",
        "true",
        "--server.address",
        "0.0.0.0",
        "--server.port",
        str(port),
    ]
    print(f"Starting Streamlit app on port {port}")
    process = subprocess.Popen(cmd, cwd=os.path.dirname(os.path.abspath(__file__)), env=os.environ.copy())
    try:
        process.wait()
    except KeyboardInterrupt:
        process.terminate()
        process.wait()


if __name__ == "__main__":
    main()
