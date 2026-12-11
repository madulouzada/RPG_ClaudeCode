# Portal do Oráculo: servidor MCP do RPG (biblioteca mcp v2)
# Cada função com @mcp.tool() vira uma FERRAMENTA que o Claude pode chamar.
import random
from datetime import datetime
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("oraculo")   # nome do servidor (do portal)

# Registro oficial da vila: a VERDADE sobre os desaparecidos.
# ⚠️ Ajuste os nomes para combinar com o seu diário!
DESAPARECIDOS = [
    {"nome": "Ana", "idade": 8, "sinal": "fita de cabelo vermelha, cavalinho de madeira"},
    {"nome": "Tico", "idade": 6, "sinal": "sardas, assobia quando tem medo"},
    {"nome": "Lena", "idade": 9, "sinal": "carrega um apito de osso"},
]

PROFECIAS = [
    "Quem confia na própria memória é presa fácil do Alucinador.",
    "A névoa imita vozes, mas não sabe o que está escrito.",
    "Três ataques ele tem; três verdades o vencem.",
    "O que está gravado em pedra não mente. O que é sussurrado, sim.",
]

@mcp.tool()
def listar_desaparecidos() -> list:
    """Retorna o registro oficial e verdadeiro das crianças desaparecidas da vila."""
    return DESAPARECIDOS

@mcp.tool()
def consultar_oraculo(pergunta: str) -> str:
    """Faz uma pergunta ao Oráculo e recebe uma profecia enigmática."""
    return f"Sobre '{pergunta}', o Oráculo diz: {random.choice(PROFECIAS)}"

@mcp.tool()
def hora_do_outro_reino() -> str:
    """Retorna a data e a hora atuais do mundo real (o 'outro reino')."""
    return datetime.now().strftime("No outro reino são %H:%M do dia %d/%m/%Y.")

if __name__ == "__main__":
    mcp.run()   # fica esperando o Claude se conectar