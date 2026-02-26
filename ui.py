# ui.py
import streamlit as st
import httpx

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Gerador de Guias de Aula", page_icon="📚", layout="wide")
st.title("📚 Gerador de Guias de Aula")

col_input, col_output = st.columns(2)

with col_input:
    modo = st.radio("Como deseja enviar os materiais?", ["Colar texto", "Upload de arquivos"], horizontal=True)

    if modo == "Colar texto":
        st.caption("Separe múltiplas entradas com `---`.")
        transcricoes_text = st.text_area(
            "Transcrições",
            placeholder="Cole a transcrição aqui...\n---\nCole outra transcrição aqui...",
            height=250,
        )
        codigos_text = st.text_area(
            "Códigos (opcional)",
            placeholder="Cole o código aqui...\n---\nCole outro arquivo aqui...",
            height=150,
        )
    else:
        transcricoes_files = st.file_uploader(
            "Transcrições",
            type=["txt", "md", "srt"],
            accept_multiple_files=True,
            help="Arquivos de texto com as transcrições das aulas",
        )
        codigos_files = st.file_uploader(
            "Códigos (opcional)",
            type=["py", "js", "ts", "java", "go", "rs", "txt", "toml", "yaml", "yml", "json", "cfg", "ini", "sh", "bat"],
            accept_multiple_files=True,
            help="Arquivos de código usados nas aulas",
        )

    gerar = st.button("🚀 Gerar Guia", type="primary", use_container_width=True)

with col_output:
    if gerar:
        # Montar listas a partir do modo escolhido
        if modo == "Colar texto":
            transcricoes = [t.strip() for t in transcricoes_text.split("---") if t.strip()]
            codigos = [c.strip() for c in codigos_text.split("---") if c.strip()]
        else:
            transcricoes = []
            for f in (transcricoes_files or []):
                transcricoes.append(f.read().decode("utf-8", errors="replace"))
            codigos = []
            for f in (codigos_files or []):
                codigos.append(f.read().decode("utf-8", errors="replace"))

        if not transcricoes:
            st.warning("Insira pelo menos uma transcrição.")
        else:
            with st.spinner("Gerando guia..."):
                try:
                    resp = httpx.post(
                        f"{API_URL}/gerar",
                        json={"transcricoes": transcricoes, "codigos": codigos},
                        timeout=120,
                    )
                    resp.raise_for_status()
                    resultado = resp.json()["markdown"]
                    st.markdown(resultado)
                    st.download_button(
                        "⬇️ Baixar Markdown",
                        data=resultado,
                        file_name="guia.md",
                        mime="text/markdown",
                    )
                except httpx.ConnectError:
                    st.error("API não está rodando. Execute: `uvicorn main:app --reload`")
                except Exception as e:
                    st.error(f"Erro: {e}")
