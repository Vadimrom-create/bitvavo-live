# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-12-01T05:06:46.055187+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : SENT-EUR | action PLACE_LIMITE_PASSIVE | opportunité 7.408 | entrée 6.450 | trend 8.600 | rang 7.080
  - Strong structure but imperfect current entry; prefer passive execution.
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : VSN-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 6.990 | entrée 6.700 | trend 8.300 | rang 6.941
  - Trend remains strong; candidate retained for re-entry instead of discarded.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. SENT-EUR — MEILLEURE_LIMITE_PASSIVE — PLACE_LIMITE_PASSIVE — rank 7.080
2. VSN-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.941
3. SHELL-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.546

## Accélération indépendante

- GWEI-EUR — CONFIRMED_ACCELERATION — score 8.344/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- TAI-EUR — CONFIRMED_ACCELERATION — score 7.062/10 — DETECTED_BUT_TOO_LATE
- XTEN-EUR — BUILDING_ACCELERATION — score 5.615/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- TREAD-EUR — BUILDING_ACCELERATION — score 5.506/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- RAD-EUR — MEMORY_DECAY_24_72H — score mémoire 8.728/10 — sources ACCELERATION — MEMORY_ONLY
- ME-EUR — MEMORY_24H — score mémoire 8.723/10 — sources ACCELERATION — MEMORY_ONLY
- GWEI-EUR — ACTIVE_NOW — score mémoire 8.344/10 — sources ACCELERATION — WATCH_ONLY
- LISTA-EUR — MEMORY_24H — score mémoire 8.226/10 — sources ACCELERATION, DECISION_LAYER — MEMORY_ONLY
- ELSA-EUR — MEMORY_DECAY_24_72H — score mémoire 7.117/10 — sources ACCELERATION, DECISION_LAYER, V4 — MEMORY_ONLY
- SENT-EUR — ACTIVE_NOW — score mémoire 7.080/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- TAI-EUR — ACTIVE_NOW — score mémoire 7.062/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- VSN-EUR — ACTIVE_NOW — score mémoire 6.941/10 — sources DECISION_LAYER — WATCH_ONLY
- DRV-EUR — MEMORY_24H — score mémoire 6.798/10 — sources DECISION_LAYER — MEMORY_ONLY
- SXT-EUR — ACTIVE_NOW — score mémoire 6.795/10 — sources V4 — WATCH_ONLY

## Audit des plus fortes hausses

- NES-EUR +28.26% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- USELESS-EUR +21.59% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- EUL-EUR +20.10% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- MANTRA-EUR +19.75% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- VANA-EUR +14.41% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- KNTQ-EUR +14.13% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- MET-EUR +13.83% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- DRV-EUR +13.48% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- BEAM-EUR +12.19% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- PARTI-EUR +10.85% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE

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
