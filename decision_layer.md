# Decision Layer V1 + boucle de contrôle — shadow

Scan : 2026-12-02T18:54:03.132188+00:00
Policy : DECISION_LAYER_V1_SHADOW au-dessus de V4_FROZEN_20260908

Cette couche ne modifie aucun score V4 et ne peut envoyer aucun ordre.
Entry est un indicateur de timing, pas un veto structurel.

## Quatre lectures obligatoires

- **MEILLEUR_ACHAT_IMMEDIAT** : aucun candidat matériel
- **MEILLEURE_LIMITE_PASSIVE** : SENT-EUR | action PLACE_LIMITE_PASSIVE | opportunité 7.412 | entrée 6.350 | trend 8.600 | rang 7.268
  - Strong structure but imperfect current entry; prefer passive execution. High extension/chase reduces rank but does not erase the setup.
- **MEILLEUR_LATENT_ACCELERATOR** : aucun candidat matériel
- **MEILLEUR_PULLBACK_REENTRY** : DRV-EUR | action ATTENDS_REPRISE_OU_REENTREE | opportunité 7.619 | entrée 6.950 | trend 8.650 | rang 7.513
  - Strong trend/opportunity retained through pullback; timing does not erase setup.

## Tous les achats immédiats

Aucun ACHETE_MAINTENANT dans le classement complet.

## Top cross-sectionnel — aperçu non exhaustif

Ce top est une vue courte multi-buckets. Il ne doit jamais être utilisé comme liste exhaustive des achats immédiats.
1. DRV-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 7.513
2. SENT-EUR — MEILLEURE_LIMITE_PASSIVE — PLACE_LIMITE_PASSIVE — rank 7.268
3. VSN-EUR — MEILLEUR_PULLBACK_REENTRY — ATTENDS_REPRISE_OU_REENTREE — rank 7.043

## Accélération indépendante

- HFT-EUR — CONFIRMED_ACCELERATION — score 8.644/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ALIGN-EUR — CONFIRMED_ACCELERATION — score 7.624/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- EDGE-EUR — BUILDING_ACCELERATION — score 5.306/10 — REQUIRES_FINAL_EXECUTION_VALIDATION
- ZEUS-EUR — BUILDING_ACCELERATION — score 4.842/10 — REQUIRES_FINAL_EXECUTION_VALIDATION

## Watchlist persistante 24–72 h

- HFT-EUR — ACTIVE_NOW — score mémoire 8.644/10 — sources ACCELERATION — WATCH_ONLY
- ALIGN-EUR — ACTIVE_NOW — score mémoire 7.624/10 — sources ACCELERATION — WATCH_ONLY
- DRV-EUR — ACTIVE_NOW — score mémoire 7.513/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- SENT-EUR — ACTIVE_NOW — score mémoire 7.268/10 — sources DECISION_LAYER, V4 — DETECTED_BUT_TOO_LATE
- VSN-EUR — ACTIVE_NOW — score mémoire 7.043/10 — sources DECISION_LAYER — WATCH_ONLY
- INIT-EUR — MEMORY_24H — score mémoire 6.851/10 — sources ACCELERATION — MEMORY_ONLY
- SXT-EUR — ACTIVE_NOW — score mémoire 6.784/10 — sources DECISION_LAYER, V4 — WATCH_ONLY
- INX-EUR — ACTIVE_NOW — score mémoire 6.777/10 — sources DECISION_LAYER — WATCH_ONLY
- SHELL-EUR — ACTIVE_NOW — score mémoire 6.294/10 — sources DECISION_LAYER — WATCH_ONLY
- SOON-EUR — MEMORY_24H — score mémoire 6.191/10 — sources DECISION_LAYER — MEMORY_ONLY

## Audit des plus fortes hausses

- MEME-EUR +94.67% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- INIT-EUR +54.55% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- WHUF-EUR +28.52% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- ZEUS-EUR +13.29% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- BILL-EUR +10.69% — INSUFFICIENT_HISTORY — couche HISTORY — action NOT_APPLICABLE
- VSN-EUR +7.97% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- CHILLGUY-EUR +7.40% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- CTR-EUR +7.33% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- RAD-EUR +6.03% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE
- REZ-EUR +5.02% — NO_CONFIRMED_SHORT_TERM_EVENT — couche NOT_APPLICABLE — action NOT_APPLICABLE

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
