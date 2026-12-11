---
name: aprender-habilidade
description: Use quando o herói aprender uma nova habilidade, magia ou técnica no RPG (pergaminho, treino, recompensa).
---

# Como o herói aprende uma skill

1. Confirme que o aprendizado aconteceu na história.
2. Explique ao jogador que você vai criar um arquivo de skill de verdade
   e peça permissão (selar o pacto).
3. Crie .claude/skills/<nome-em-minusculas>/SKILL.md seguindo o MODELO.
4. Adicione a skill em "Skills aprendidas" na ficha do herói.
5. Narre o aprendizado e mostre:

   📜 NOVA SKILL APRENDIDA: <Nome>
   📁 Gravada em .claude/skills/<nome>/SKILL.md
   🛏️ Durma na taverna (nova sessão) para que ela assente.

   🧠 VOCÊ DESCOBRIU: Skills
   No Claude Code: uma skill é uma pasta com instruções que o Claude
   usa sozinho quando o assunto combina com a descrição dela.

## Regras de equilíbrio
- Toda skill tem custo: mana, vida, ouro ou "1 vez por luta".
- Efeitos usam o rolar.py, nunca um valor fixo poderoso.
- No máximo 1 skill nova por sessão.

## MODELO
```
---
name: <nome>
description: Use quando o herói usar <Nome> no RPG.
---
# <Nome>
- Tipo: ataque | cura | utilidade
- Custo: <custo>
- Efeito: rode rolar.py com <dados> e o nome "<Nome>"; <o que acontece>
- Limite: <quando pode usar>
```