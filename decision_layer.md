# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-12-04T10:22:51.437458+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : aucun candidat matériel
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : aucun candidat matériel

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
Aucun candidat ne remplit actuellement un bucket décisionnel.

## Accélération indépendante

- SOMI-EUR — CONFIRMED_ACCELERATION — score 7.788/10 — DETECTED_BUT_TOO_LATE
- MOVE-EUR — CONFIRMED_ACCELERATION — score 7.613/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- KNTQ-EUR — BUILDING_ACCELERATION — score 6.374/10 — DETECTED_BUT_TOO_LATE
- FTT-EUR — BUILDING_ACCELERATION — score 6.227/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- KITE-EUR — BUILDING_ACCELERATION — score 5.907/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- POND-EUR — BUILDING_ACCELERATION — score 5.716/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- LAPTOP-EUR — BUILDING_ACCELERATION — score 5.297/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- INIT-EUR — BUILDING_ACCELERATION — score 5.257/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ZIG-EUR — BUILDING_ACCELERATION — score 5.216/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ACU-EUR — BUILDING_ACCELERATION — score 4.896/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- SOMI-EUR — ACTIVE_NOW — score mémoire 7.788/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- MOVE-EUR — ACTIVE_NOW — score mémoire 7.613/10 — sources ACCELERATION — WATCH_ONLY
- SENT-EUR — MEMORY_24H — score mémoire 6.701/10 — sources DECISION_LAYER, V4 — MEMORY_ONLY
- ESP-EUR — MEMORY_24H — score mémoire 6.487/10 — sources DECISION_LAYER — MEMORY_ONLY
- SXT-EUR — MEMORY_24H — score mémoire 6.425/10 — sources DECISION_LAYER, V4 — MEMORY_ONLY
- KNTQ-EUR — ACTIVE_NOW — score mémoire 6.374/10 — sources ACCELERATION — DETECTED_BUT_TOO_LATE
- FTT-EUR — ACTIVE_NOW — score mémoire 6.227/10 — sources ACCELERATION — WATCH_ONLY
- BILL-EUR — MEMORY_24H — score mémoire 6.018/10 — sources ACCELERATION — MEMORY_ONLY
- KITE-EUR — ACTIVE_NOW — score mémoire 5.907/10 — sources ACCELERATION — WATCH_ONLY
- ALIGN-EUR — MEMORY_24H — score mémoire 5.874/10 — sources ACCELERATION — MEMORY_ONLY

## Audit des plus fortes hausses

- BIGTIME-EUR +42.19% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ZEUS-EUR +22.82% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- O-EUR +19.59% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- TRIA-EUR +16.81% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- SOMI-EUR +16.08% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- ACT-EUR +15.01% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- KNTQ-EUR +12.36% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- POND-EUR +11.90% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ZAMA-EUR +11.52% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- XDC-EUR +11.38% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE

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
