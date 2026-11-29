# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-11-29T16:23:42.630653+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : aucun candidat matériel
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : SENT-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 7.238 | entrée 6.250 | trend 8.650 | rang 7.204
  - Trend remains strong; candidate retained for re-entry instead of discarded.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. SENT-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 7.204
2. LISTA-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.827
3. TREAD-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.048

## Accélération indépendante

- CNPY-EUR — CONFIRMED_ACCELERATION — score 9.033/10 — DETECTED_BUT_TOO_LATE
- SKY-EUR — CONFIRMED_ACCELERATION — score 8.247/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ALIGN-EUR — CONFIRMED_ACCELERATION — score 6.582/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- LAPTOP-EUR — BUILDING_ACCELERATION — score 5.235/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ACT-EUR — BUILDING_ACCELERATION — score 5.220/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- CNPY-EUR — ACTIVE_NOW — score mémoire 9.033/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- TAI-EUR — MEMORY_24H — score mémoire 9.000/10 — sources ACCELERATION — MEMORY_ONLY
- ONDO-EUR — MEMORY_24H — score mémoire 8.772/10 — sources ACCELERATION — MEMORY_ONLY
- CFG-EUR — MEMORY_24H — score mémoire 8.281/10 — sources ACCELERATION — MEMORY_ONLY
- SKY-EUR — ACTIVE_NOW — score mémoire 8.247/10 — sources ACCELERATION — WATCH_ONLY
- O-EUR — MEMORY_24H — score mémoire 8.205/10 — sources ACCELERATION, V4 — MEMORY_ONLY
- SLX-EUR — MEMORY_24H — score mémoire 7.637/10 — sources ACCELERATION — MEMORY_ONLY
- EDGE-EUR — MEMORY_24H — score mémoire 7.363/10 — sources ACCELERATION — MEMORY_ONLY
- SENT-EUR — ACTIVE_NOW — score mémoire 7.204/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- ELSA-EUR — ACTIVE_NOW — score mémoire 7.026/10 — sources ACCELERATION, DECISION_LAYER, V4 — DETECTED_BUT_TOO_LATE

## Audit des plus fortes hausses

- TAI-EUR +215.61% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ICNT-EUR +35.66% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- CVC-EUR +17.85% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- THE-EUR +17.83% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- PARTI-EUR +14.17% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- KNTQ-EUR +13.01% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ROBO-EUR +12.37% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- AVA-EUR +10.92% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- LIGHTER-EUR +9.86% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ESP-EUR +8.88% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE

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
