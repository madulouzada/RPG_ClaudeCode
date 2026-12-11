# ⚔️ A Profecia do Alucinador: um RPG que ensina Claude Code

## O que é este jogo?
É um RPG de fantasia medieval jogado só com texto. O **Claude** faz o papel de Mestre do
Jogo: ele narra, rola os dados e controla o mundo. **Você** é o herói.

O detalhe especial é que os poderes do jogo são recursos de verdade do Claude Code.
Quando seu herói aprende uma habilidade, o Claude cria uma **skill**. Quando alguém
entra no grupo, nasce um **agente**. As runas mágicas são **hooks**, e os portais são
servidores **MCP**. Você aprende Claude Code enquanto joga, e cada descoberta fica
guardada no **Grimório** (a pasta `grimorio/`).

## O que você precisa ter instalado
1. **Claude Code**: siga as instruções em https://docs.claude.com/claude-code
   Para testar, abra um terminal e digite `claude --version`.
2. **Python 3.10 ou mais novo**: baixe em https://www.python.org
   (no Windows, marque a opção "Add Python to PATH" na instalação).
   Para testar, digite `python --version`.
3. **Biblioteca MCP para Python**, que faz o Portal do Oráculo funcionar:
   ```
   pip install mcp
   ```
   O `portais/oraculo.py` precisa da versão 2 ou mais nova. Se der erro, rode
   `pip install --upgrade mcp`.
4. **Git** (opcional, mas recomendado): https://git-scm.com
   Ele serve para "salvar o jogo" com commits e voltar atrás se algo der errado.

## Como abrir o jogo
1. Coloque a pasta `kit-jogador` onde quiser (por exemplo, em Documentos) e renomeie se
   quiser. Não deixe ela dentro de outro projeto que tenha um `CLAUDE.md`: o Claude lê
   também os `CLAUDE.md` das pastas acima e misturaria as regras.
2. Abra um terminal **dentro da pasta** do jogo:
   - Windows: abra a pasta no Explorador, clique na barra de endereço, digite `cmd` e Enter.
   - Mac/Linux: `cd caminho/da/pasta`
3. (Opcional) Salve o ponto de partida:
   ```
   git init
   git add .
   git commit -m "Inicio da aventura"
   ```
4. Digite `claude` e aperte Enter.

## Como aprovar o servidor "oraculo"
Na primeira vez que você abrir o Claude na pasta, ele vai ver o arquivo `.mcp.json` e
perguntar se você confia no servidor MCP **oraculo** deste projeto. Escolha a opção de
**aprovar/usar**. Ele só roda o `portais/oraculo.py` no seu próprio computador.

Para conferir se deu certo, digite `/mcp` dentro do Claude: o **oraculo** deve aparecer
como conectado. Se aparecer com erro, confira os passos 2 e 3 da instalação.

## O primeiro comando
Dentro do Claude, escreva:

```
vamos começar a aventura
```

## Dicas para a jornada
- Escreva **[DEV]** antes de uma pergunta para o Mestre sair do personagem e explicar o
  que está fazendo no Claude Code.
- `/status` mostra a ficha do seu herói.
- `/grimorio` mostra tudo o que você já aprendeu.
- `/rolar 1d20` rola dados.
- `/agents` mostra os seus companheiros (agentes).
- Quando o Claude pedir permissão para criar ou rodar algo, leia com calma: no jogo isso
  se chama **selar um pacto**.
- **Dormir** = fechar o Claude e abrir de novo. Skills e agentes novos só aparecem depois disso.
- O arquivo `CLAUDE.md` é o **Códex**, as leis do mundo. Leia à vontade, mas não deixe o
  Mestre alterá-lo durante o jogo.

Boa sorte, herói. Pedra-Funda precisa de você. 🗡️
