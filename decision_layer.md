# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-12-03T20:09:36.880800+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : aucun candidat matériel
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : SENT-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 6.898 | entrée 6.300 | trend 7.700 | rang 6.701
  - Trend remains strong; candidate retained for re-entry instead of discarded.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. SENT-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.701
2. ESP-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.487
3. SXT-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.425

## Accélération indépendante

- ALIGN-EUR — BUILDING_ACCELERATION — score 5.874/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- BILL-EUR — BUILDING_ACCELERATION — score 5.639/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- HFT-EUR — MEMORY_DECAY_24_72H — score mémoire 8.417/10 — sources ACCELERATION — MEMORY_ONLY
- DRV-EUR — MEMORY_DECAY_24_72H — score mémoire 7.316/10 — sources DECISION_LAYER, V4 — MEMORY_ONLY
- VSN-EUR — MEMORY_DECAY_24_72H — score mémoire 6.859/10 — sources DECISION_LAYER — MEMORY_ONLY
- SENT-EUR — ACTIVE_NOW — score mémoire 6.701/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- INX-EUR — MEMORY_DECAY_24_72H — score mémoire 6.599/10 — sources DECISION_LAYER — MEMORY_ONLY
- ESP-EUR — ACTIVE_NOW — score mémoire 6.487/10 — sources DECISION_LAYER — WATCH_ONLY
- SXT-EUR — ACTIVE_NOW — score mémoire 6.425/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- SHELL-EUR — MEMORY_DECAY_24_72H — score mémoire 6.129/10 — sources DECISION_LAYER — MEMORY_ONLY
- BILL-EUR — ACTIVE_NOW — score mémoire 6.018/10 — sources ACCELERATION — WATCH_ONLY
- ALIGN-EUR — ACTIVE_NOW — score mémoire 5.874/10 — sources ACCELERATION — WATCH_ONLY

## Audit des plus fortes hausses

- STRK-EUR +40.35% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ALGO-EUR +23.90% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- WHUF-EUR +16.72% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- TRIA-EUR +11.85% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- O-EUR +7.18% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- FUEL-EUR +5.05% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- POND-EUR +4.83% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- NEAR-EUR +4.07% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ZK-EUR +3.53% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- SOMI-EUR +2.39% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE

## Gestion des positions détenues

Policy : STAGED_10_20_RUNNER_V1
- +10% : prise partielle 35%.
- +20% : seconde prise 35%.
- Runner conservé : 30%.
- Revue coût d'opportunité après 72 h ; sortie seulement avant la première partielle, proche/sous le PRU et avec momentum 15m affaibli.
- Pas de stop serré mécaniquement après une petite hausse ; le stop reste lié à l'invalidation structurelle.

## Garde-fous

- Veto uniquement pour défauts structurels de données/exécution.
- Les diagnostics de chase/mèche réduisent le rang mais n'effacent pas seuls une opportunité forte.
- Les décisions sont archivées par scan pour mesurer a posteriori chaque rejet et chaque promotion.
- La mémoire et l'accélération restent en shadow : elles ne peuvent pas déclencher un email d'achat.
- Aucune probabilité +10/+20/+30/+40 % n'est produite tant qu'elle n'est pas calibrée.
