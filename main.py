# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from agent import gerar_aula

app = FastAPI(
    title="Gerador de Guias de Aula",
    description="Recebe transcrições e códigos, retorna um guia em Markdown.",
    version="0.1.0",
)


class AulaRequest(BaseModel):
    transcricoes: list[str]
    codigos: list[str] = []


class AulaResponse(BaseModel):
    markdown: str


@app.post("/gerar", response_model=AulaResponse)
def endpoint_gerar_aula(req: AulaRequest):
    resultado = gerar_aula(req.transcricoes, req.codigos)
    return AulaResponse(markdown=resultado)


@app.get("/health")
def health():
    return {"status": "ok"}

