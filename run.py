# run.py — modo local (offline)
import subprocess
import sys
import time
import signal

def main():
    api = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--reload", "--port", "8000"],
        cwd=".",
    )

    time.sleep(2)

    ui = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "ui.py", "--server.port", "8501"],
        cwd=".",
    )

    print("\n✅ Tudo rodando (modo local)!")
    print("   API:       http://localhost:8000/docs")
    print("   Streamlit: http://localhost:8501")
    print("\n   Ctrl+C para encerrar tudo.\n")

    processos = [api, ui]

    def encerrar(*_):
        for p in processos:
            p.terminate()
        sys.exit(0)

    signal.signal(signal.SIGINT, encerrar)
    signal.signal(signal.SIGTERM, encerrar)

    try:
        api.wait()
        ui.wait()
    except KeyboardInterrupt:
        encerrar()


if __name__ == "__main__":
    main()
