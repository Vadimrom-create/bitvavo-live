# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-12-04T19:23:28.155838+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : aucun candidat matériel
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : XAN-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 6.525 | entrée 4.350 | trend 8.050 | rang 6.334
  - Trend remains strong; candidate retained for re-entry instead of discarded.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. XAN-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 6.334

## Accélération indépendante

- VVV-EUR — CONFIRMED_ACCELERATION — score 9.089/10 — DETECTED_BUT_TOO_LATE
- MOVR-EUR — CONFIRMED_ACCELERATION — score 8.500/10 — DETECTED_BUT_TOO_LATE
- HFT-EUR — CONFIRMED_ACCELERATION — score 8.189/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ZEUS-EUR — CONFIRMED_ACCELERATION — score 7.185/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- PUMP-EUR — CONFIRMED_ACCELERATION — score 7.022/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ACT-EUR — CONFIRMED_ACCELERATION — score 7.014/10 — DETECTED_BUT_TOO_LATE
- MON-EUR — CONFIRMED_ACCELERATION — score 6.644/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- MLN-EUR — BUILDING_ACCELERATION — score 6.341/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- INJ-EUR — BUILDING_ACCELERATION — score 6.304/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- AZTEC-EUR — BUILDING_ACCELERATION — score 5.926/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- VVV-EUR — ACTIVE_NOW — score mémoire 9.089/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- MOVR-EUR — ACTIVE_NOW — score mémoire 8.500/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- HFT-EUR — ACTIVE_NOW — score mémoire 8.189/10 — sources ACCELERATION — WATCH_ONLY
- SOMI-EUR — MEMORY_24H — score mémoire 7.788/10 — sources ACCELERATION — MEMORY_ONLY
- MOVE-EUR — MEMORY_24H — score mémoire 7.613/10 — sources ACCELERATION — MEMORY_ONLY
- ZEUS-EUR — ACTIVE_NOW — score mémoire 7.185/10 — sources ACCELERATION — WATCH_ONLY
- PUMP-EUR — ACTIVE_NOW — score mémoire 7.022/10 — sources ACCELERATION — WATCH_ONLY
- ACT-EUR — ACTIVE_NOW — score mémoire 7.014/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- SENT-EUR — MEMORY_24H — score mémoire 6.701/10 — sources DECISION_LAYER, V4 — MEMORY_ONLY
- MON-EUR — ACTIVE_NOW — score mémoire 6.644/10 — sources ACCELERATION — WATCH_ONLY

## Audit des plus fortes hausses

- BIGTIME-EUR +24.72% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ACT-EUR +19.30% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- O-EUR +14.84% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- MLN-EUR +12.04% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- XAN-EUR +8.19% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- XDC-EUR +7.01% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- KNTQ-EUR +7.00% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- MMT-EUR +6.58% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ARB-EUR +6.40% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- MEGA-EUR +6.33% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE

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
