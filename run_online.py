# run_online.py — modo online (ngrok)
import subprocess
import sys
import time
import signal
import httpx

def obter_url_ngrok(tentativas=10):
    """Consulta a API local do ngrok pra pegar a URL pública."""
    for _ in range(tentativas):
        try:
            resp = httpx.get("http://localhost:4040/api/tunnels", timeout=3)
            tunnels = resp.json().get("tunnels", [])
            for t in tunnels:
                if t.get("proto") == "https":
                    return t["public_url"]
            if tunnels:
                return tunnels[0]["public_url"]
        except Exception:
            pass
        time.sleep(1)
    return None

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

    time.sleep(3)

    ngrok = subprocess.Popen(
        ["ngrok", "http", "8501", "--log", "stdout"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    time.sleep(2)

    url = obter_url_ngrok()

    print("\n✅ Tudo rodando (modo online)!")
    print("   API local:  http://localhost:8000/docs")
    print("   Streamlit:  http://localhost:8501")
    if url:
        print(f"\n   🔗 LINK PÚBLICO: {url}")
        print(f"\n   Manda esse link pro pessoal ☝️")
    else:
        print("\n   ⚠️ Não consegui pegar o link. Confira em http://localhost:4040")
    print("\n   Ctrl+C para encerrar tudo.\n")

    processos = [api, ui, ngrok]

    def encerrar(*_):
        for p in processos:
            p.terminate()
        sys.exit(0)

    signal.signal(signal.SIGINT, encerrar)
    signal.signal(signal.SIGTERM, encerrar)

    try:
        api.wait()
        ui.wait()
        ngrok.wait()
    except KeyboardInterrupt:
        encerrar()


if __name__ == "__main__":
    main()
