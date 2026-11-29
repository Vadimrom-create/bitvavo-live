# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-11-29T00:17:42.090524+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : aucun candidat matériel
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : SENT-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 7.421 | entrée 7.650 | trend 8.450 | rang 7.305
  - Strong trend/opportunity retained through pullback; timing does not erase setup.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. SENT-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 7.305
2. LISTA-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.261
3. ELSA-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.078

## Accélération indépendante

- ONDO-EUR — CONFIRMED_ACCELERATION — score 8.772/10 — DETECTED_BUT_TOO_LATE
- CFG-EUR — CONFIRMED_ACCELERATION — score 8.281/10 — DETECTED_BUT_TOO_LATE
- O-EUR — CONFIRMED_ACCELERATION — score 8.033/10 — DETECTED_BUT_TOO_LATE
- SLX-EUR — CONFIRMED_ACCELERATION — score 7.637/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- EDGE-EUR — CONFIRMED_ACCELERATION — score 7.363/10 — DETECTED_BUT_TOO_LATE
- ELSA-EUR — CONFIRMED_ACCELERATION — score 6.818/10 — DETECTED_BUT_TOO_LATE

## Watchlist persistante 24–72 h

- TAI-EUR — MEMORY_24H — score mémoire 9.000/10 — sources ACCELERATION — MEMORY_ONLY
- ONDO-EUR — ACTIVE_NOW — score mémoire 8.772/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- SOSO-EUR — MEMORY_24H — score mémoire 8.282/10 — sources ACCELERATION — MEMORY_ONLY
- CFG-EUR — ACTIVE_NOW — score mémoire 8.281/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- O-EUR — ACTIVE_NOW — score mémoire 8.033/10 — sources ACCELERATION, V4 — DETECTED_BUT_TOO_LATE
- SLX-EUR — ACTIVE_NOW — score mémoire 7.637/10 — sources ACCELERATION — WATCH_ONLY
- EDGE-EUR — ACTIVE_NOW — score mémoire 7.363/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- SENT-EUR — ACTIVE_NOW — score mémoire 7.305/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- NOM-EUR — MEMORY_DECAY_24_72H — score mémoire 6.858/10 — sources ACCELERATION — MEMORY_ONLY
- WLFI-EUR — MEMORY_24H — score mémoire 6.825/10 — sources ACCELERATION — MEMORY_ONLY

## Audit des plus fortes hausses

- TAI-EUR +52.16% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- O-EUR +30.33% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- PARTI-EUR +22.06% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ELSA-EUR +21.94% — DETECTED_EARLY — couche NONE — action INTERPRETATION
- LISTA-EUR +15.37% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- WHUF-EUR +10.22% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- NES-EUR +7.41% — DETECTED_EARLY — couche NONE — action INTERPRETATION
- BTT-EUR +6.30% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- CFG-EUR +6.08% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- SENT-EUR +5.79% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE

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
