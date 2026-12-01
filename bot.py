#!/usr/bin/env python3
"""
Agent Looper - version Wabi simple (débutant)
Adapte le Grok Bot "Agent Looper" : il essaie, corrige, relance
jusqu'à ce que le test d'acceptation passe (ou N essais max).

Original Grok Bot : https://x.ai/bot/AETdGbRRNWfckrRGv22LD
Description : "Keeps a local coding agent iterating until your acceptance test passes"

Principe en 3 étapes :
1. Tu donnes la tâche + le test d'acceptation (commande)
2. Le script lance le test, note l'erreur dans log.txt
3. Il tente une correction simple, puis relance. Arrêt quand OK ou essais max.

Ce n'est PAS un agent LLM qui réécrit du code tout seul comme Grok Bot.
C'est la même idée en mini : boucle Essaie -> Corrige -> Teste, avec journal.
Pour un vrai agent qui corrige avec IA, il faudrait brancher une API LLM.
"""
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# --- Config simple à changer ---
TASK = "Faire passer test_acceptance.py (fonction add correcte)"
ACCEPTANCE_CMD = [sys.executable, "test_acceptance.py"]
MAX_ATTEMPTS = 3
LOG_FILE = Path("log.txt")

def log(msg: str):
    line = f"[{datetime.now(timezone.utc).isoformat()}] {msg}"
    print(line, flush=True)
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(line + "\n")

def run_acceptance() -> tuple[bool, str]:
    result = subprocess.run(
        ACCEPTANCE_CMD,
        capture_output=True,
        text=True,
        timeout=30,
    )
    return result.returncode == 0, (result.stdout + result.stderr).strip()

def try_fix(attempt: int):
    """Correction simple et déterministe pour la démo.
    En cas réel, c'est ici qu'on appellerait un LLM / un agent de code.
    Exemple : réécrire task.py avec la bonne fonction.
    """
    log(f"--- Tentative de correction #{attempt} ---")
    if attempt == 1:
        fix = Path("task.py")
        fix.write_text(
            "# Corrigé par Agent Looper (essai 1)\ndef add(a, b):\n    return a + b\n",
            encoding="utf-8",
        )
        log("Correction appliquée : réécriture de task.py avec def add(a,b)")
    else:
        log("Aucune autre correction simple à tenter.")

def main():
    LOG_FILE.write_text("", encoding="utf-8")
    log("=" * 50)
    log(f"Agent Looper Wabi démarré - tâche : {TASK}")
    log(f"Critère d'acceptation : {' '.join(ACCEPTANCE_CMD)}")
    log(f"Max essais : {MAX_ATTEMPTS}")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        log(f"\nEssai {attempt}/{MAX_ATTEMPTS}")
        ok, out = run_acceptance()
        log(f"Résultat test : {'OK' if ok else 'ECHEC'}")
        if out:
            log("Sortie test (tronquée 500 car.) : " + out[:500])

        if ok:
            log(f"SUCCES à l'essai {attempt}. Arrêt de la boucle.")
            return 0

        log("Test échoué. On corrige puis on relance...")
        try_fix(attempt)
        time.sleep(0.5)

    log(f"ECHEC après {MAX_ATTEMPTS} essais. Arrêt.")
    return 1

if __name__ == "__main__":
    sys.exit(main())
