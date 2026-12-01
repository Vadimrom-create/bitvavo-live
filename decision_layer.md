# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-12-01T23:54:28.099543+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : aucun candidat matériel
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : DRV-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 7.323 | entrée 7.250 | trend 8.650 | rang 7.330
  - Trend remains strong; candidate retained for re-entry instead of discarded.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. DRV-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 7.330
2. VSN-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.876
3. SOON-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.191

## Accélération indépendante

- INIT-EUR — CONFIRMED_ACCELERATION — score 6.851/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- GWEI-EUR — MEMORY_24H — score mémoire 8.344/10 — sources ACCELERATION — MEMORY_ONLY
- DRV-EUR — ACTIVE_NOW — score mémoire 7.330/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- SENT-EUR — ACTIVE_NOW — score mémoire 7.306/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- TAI-EUR — MEMORY_24H — score mémoire 7.062/10 — sources ACCELERATION — MEMORY_ONLY
- ME-EUR — MEMORY_DECAY_24_72H — score mémoire 7.057/10 — sources ACCELERATION — MEMORY_ONLY
- VSN-EUR — ACTIVE_NOW — score mémoire 6.876/10 — sources DECISION_LAYER — WATCH_ONLY
- INIT-EUR — ACTIVE_NOW — score mémoire 6.851/10 — sources ACCELERATION — WATCH_ONLY
- SXT-EUR — MEMORY_24H — score mémoire 6.795/10 — sources V4 — MEMORY_ONLY
- LISTA-EUR — MEMORY_DECAY_24_72H — score mémoire 6.655/10 — sources ACCELERATION, DECISION_LAYER — MEMORY_ONLY
- SHELL-EUR — MEMORY_24H — score mémoire 6.546/10 — sources DECISION_LAYER — MEMORY_ONLY

## Audit des plus fortes hausses

- ZEUS-EUR +39.27% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- GNS-EUR +28.00% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- WHUF-EUR +23.01% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- USELESS-EUR +11.72% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- TRUMP-EUR +9.91% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- WLFI-EUR +9.87% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- SQD-EUR +8.68% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- INIT-EUR +8.51% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- UP-EUR +8.09% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- INX-EUR +8.09% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE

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
