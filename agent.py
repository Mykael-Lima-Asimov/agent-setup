# agent.py
from pathlib import Path
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.tavily import TavilyTools

load_dotenv()

_DIR = Path(__file__).parent
system_prompt = (_DIR / "prompt.md").read_text(encoding="utf-8")
output_example = (_DIR / "outputex.md").read_text(encoding="utf-8")

agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    tools=[TavilyTools()],
    description=system_prompt,
    additional_context=f"## Exemplo de estrutura de saída esperada:\n\n{output_example}",
    markdown=True,
)


def gerar_aula(transcricoes: list[str], codigos: list[str]) -> str:
    secao_transcricoes = "\n\n---\n\n".join(
        f"### Transcrição {i+1}\n\n{t}" for i, t in enumerate(transcricoes)
    )
    secao_codigos = "\n\n---\n\n".join(
        f"### Arquivo {i+1}\n\n```\n{c}\n```" for i, c in enumerate(codigos)
    )

    input_completo = f"""
## Transcrições
{secao_transcricoes}

## Códigos
{secao_codigos}
"""

    return agent.run(input_completo).content
