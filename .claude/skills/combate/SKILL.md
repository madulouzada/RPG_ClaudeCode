---
name: combate
description: Use em qualquer luta, teste de habilidade ou rolagem de dados no RPG.
---

# Regras de combate

Toda rolagem DEVE ser feita rodando:
python .claude/skills/combate/rolar.py <expressão>

## Turno de ataque
1. Ataque: role 1d20 + Ataque do atacante.
2. Se o total for MAIOR OU IGUAL à Defesa do alvo → acertou.
3. Dano: role o dado da arma (ex: adaga = 1d4).
4. Atualize a vida no arquivo da ficha.

## Críticos
- 20 natural no d20 → dano dobrado, narre algo épico.
- 1 natural → falha desastrosa, narre algo cômico.

## Inimigos
Crie inimigos com Vida, Ataque, Defesa e dado de dano,
e mostre isso ao jogador no início da luta.

## Se o script falhar
- Se o rolar.py der erro, NÃO role de novo em silêncio.
- Avise o jogador, mostre o erro e só então rode outra vez.
- Nunca rode o script mais de uma vez para a mesma rolagem.