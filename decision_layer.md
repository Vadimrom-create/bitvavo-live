# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-11-29T07:16:44.788836+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : aucun candidat matériel
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : LISTA-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 6.746 | entrée 7.000 | trend 8.100 | rang 6.541
  - Trend remains strong; candidate retained for re-entry instead of discarded.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. LISTA-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.541

## Accélération indépendante

- O-EUR — CONFIRMED_ACCELERATION — score 8.205/10 — DETECTED_BUT_TOO_LATE
- ZEUS-EUR — BUILDING_ACCELERATION — score 5.645/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- TAI-EUR — MEMORY_24H — score mémoire 9.000/10 — sources ACCELERATION — MEMORY_ONLY
- ONDO-EUR — MEMORY_24H — score mémoire 8.772/10 — sources ACCELERATION — MEMORY_ONLY
- CFG-EUR — MEMORY_24H — score mémoire 8.281/10 — sources ACCELERATION — MEMORY_ONLY
- O-EUR — ACTIVE_NOW — score mémoire 8.205/10 — sources ACCELERATION, V4 — DETECTED_BUT_TOO_LATE
- SLX-EUR — MEMORY_24H — score mémoire 7.637/10 — sources ACCELERATION — MEMORY_ONLY
- SOSO-EUR — MEMORY_DECAY_24_72H — score mémoire 7.537/10 — sources ACCELERATION — MEMORY_ONLY
- EDGE-EUR — MEMORY_24H — score mémoire 7.363/10 — sources ACCELERATION — MEMORY_ONLY
- SENT-EUR — ACTIVE_NOW — score mémoire 7.274/10 — sources DECISION_LAYER, V4 — DETECTED_BUT_TOO_LATE
- WLFI-EUR — MEMORY_24H — score mémoire 6.825/10 — sources ACCELERATION — MEMORY_ONLY
- ELSA-EUR — MEMORY_24H — score mémoire 6.818/10 — sources ACCELERATION, DECISION_LAYER, V4 — MEMORY_ONLY

## Audit des plus fortes hausses

- O-EUR +41.71% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- TAI-EUR +26.68% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ELSA-EUR +16.35% — DETECTED_EARLY — couche NONE — action INTERPRETATION
- THE-EUR +16.14% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- PARTI-EUR +15.37% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- NES-EUR +14.73% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- LISTA-EUR +12.89% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- SENT-EUR +9.48% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- WHUF-EUR +6.83% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ICNT-EUR +6.69% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE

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
