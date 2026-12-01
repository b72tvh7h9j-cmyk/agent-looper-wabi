# Agent Looper - version Wabi

Version simple pour débutant du Grok Bot [Agent Looper](https://x.ai/bot/AETdGbRRNWfckrRGv22LD).

> "Keeps a local coding agent iterating until your acceptance test passes"

## L'idée, en 3 étapes

1. **Tu donnes la tâche + le test** : ici `test_acceptance.py` vérifie que `add(2,3) == 5`.
2. **Le bot essaie** : il lance le test, écrit le résultat dans `log.txt`.
3. **Le bot corrige et relance** : `bot.py` corrige `task.py`, puis relance. Arrêt quand le test passe ou après 3 essais max.

## Fichiers

- `bot.py` — la boucle Essaie -> Corrige -> Teste
- `task.py` — le code à réparer (volontairement faux au départ : `a - b`)
- `test_acceptance.py` — le test d'acceptation, ne pas changer
- `log.txt` — le journal de chaque essai
- `.github/workflows/bot.yml` — GitHub Actions pour lancer sans ordi

## Lancer sans ordi (GitHub)

1. Va sur le dépôt GitHub `b72tvh7h9j-cmyk/agent-looper-wabi`
2. Onglet **Actions** > **Agent Looper Wabi** > **Run workflow** > **Run workflow**
3. Attends 10-20 secondes, regarde le run : il doit finir en vert (Succès)
4. Télécharge l'artefact `agent-looper-log` pour voir `log.txt`

## Lancer sur ordi (optionnel)

```bash
python3 bot.py
cat log.txt
```

## Adapter à ta vraie tâche

Dans `bot.py`, change en haut :
- `TASK = "..."`
- `ACCEPTANCE_CMD = [sys.executable, "ton_test.py"]`
- `try_fix()` : c'est là qu'on branchera plus tard une vraie correction (manuel ou IA)

## Limites honnêtes

- Ce n'est pas un LLM : la correction est simple et déterministe pour l'exemple.
- Pour corriger n'importe quel code avec IA, il faudrait une clé API LLM.
- Ne met jamais ta clé API dans le dépôt public.

Licence : CC0-1.0 (comme le catalogue awesome-grokbot).
