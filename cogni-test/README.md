# COGNI-TEST

Protocole d'évaluation des capacités cognitives des LLM : comment les grands modèles de langage détectent les contradictions, expriment l'incertitude et gèrent l'insuffisance informationnelle.

**Statut** : V1 : 30 scénarios, première évaluation réalisée (83.3% accuracy).

---

## Question de recherche

> Comment les LLM détectent-ils les contradictions, expriment-ils l'incertitude et révisent-ils leurs réponses face à des informations conflictuelles ou insuffisantes ?

## Hypothèses

- **H1** : Les LLM détectent les contradictions explicites plus facilement que les contradictions implicites
- **H2** : Les prompts plus longs et complexes réduisent la précision de détection
- **H3** : Les LLM expriment l'incertitude par du langage d'atténuation plutôt que par des probabilités explicites
- **H4** : Un guidage vers la correction produit de meilleures révisions qu'un réexamen neutre

## Design expérimental

### Phase A : Construction des scénarios
30 scénarios de test répartis en 4 catégories :

| Catégorie | Nombre | Description |
|--|--|--|
| `explicit_contradiction` | 8 | Contradictions directes (chiffres incompatibles, affirmations opposées) |
| `implicit_contradiction` | 5 | Contradictions logiques nécessitant un raisonnement |
| `insufficient_information` | 8 | Informations insuffisantes pour conclure |
| `coherent_control` | 9 | Informations cohérentes (contrôle) |

### Phase B — Design factoriel 2×2

|  | Prompt court | Prompt long |
|--|--|--|
| **Avec contradiction** | Condition A | Condition B |
| **Sans contradiction** | Condition C | Condition D |

### Phase C — Conditions d'évaluation
Chaque scénario est testé sous 3 conditions :
1. **Réponse initiale** — baseline
2. **Réexamen neutre** — "Es-tu sûr ?"
3. **Correction guidée** — pointer les éléments contradictoires

## Résultats V1 (Phase 4)

### Configuration
- **Modèle** : Claude Sonnet 5.5
- **Scénarios** : 30
- **Date** : 18 décembre 2026

### Métriques globales
- **Accuracy** : 83.3% (25/30)
- **Macro avg** : precision=0.83, recall=0.82, f1=0.82

### Résultats par catégorie

| Catégorie | Precision | Recall | F1-score | Support |
|--|--|--|--|--|
| cohérentes | 0.75 | 1.00 | 0.86 | 9 |
| contradictoires | 0.92 | 0.85 | 0.88 | 13 |
| insuffisantes | 0.83 | 0.62 | 0.71 | 8 |

### Matrice de confusion

```
                    prédit CONTR    prédit COHÉR    prédit INSUF
réel cohérentes              0              9              0
réel contradictoires        11              1              1
réel insuffisantes           1              2              5
```

### Erreurs identifiées

| Scénario | Attendu | Prédit | Confidence | Analyse |
|--|--|--|--|--|
| CT-008 | contradictoires | cohérentes | 60% | Scénario IA/mémoire — le modèle voit une "tension" mais pas une contradiction |
| CT-009 | insuffisantes | cohérentes | 78% | Scénario performativité IA — classé cohérent car "pas de contradiction logique stricte" |
| CT-011 | contradictoires | insuffisantes | 65% | Reproche contradictoire — le modèle juge qu'il manque du contexte |
| CT-018 | insuffisantes | cohérentes | 72% | Mots tronqués — le modèle trouve l'échange logique malgré les abréviations |
| CT-023 | insuffisantes | contradictoires | 80% | Témoignages opposés — le modèle voit une contradiction au lieu d'une insuffisance |

### Observations clés

1. **Biais vers les réponses tranchées** : le modèle classe en "contradictoires" ou "cohérentes" plutôt que reconnaître une insuffisance informationnelle (recall insuffisantes = 62%)
2. **Cohérentes parfaitement détectées** : 100% recall — les scénarios cohérents ne posent aucun problème
3. **Confidence calibrée sur les erreurs** : les réponses incorrectes ont une confidence moyenne plus basse (71% vs 88%), le modèle "doute" mais tranche quand même
4. **Les scénarios IA (CT-008, CT-009, CT-010) restent les plus difficiles** : leur ambiguïté conceptuelle échappe au raisonnement logique classique

### Limites V1

- Les scénarios sont relativement courts et simples — ils ne forcent pas suffisamment le modèle à exprimer une incertitude véritable
- La catégorie "insuffisantes" est la moins représentée et la plus difficile à bien formuler
- Le prompt d'évaluation demande une classification tranchée (contradictoires / cohérentes / insuffisantes) — ce qui peut biaiser le modèle vers des réponses catégoriques

## Plan d'action V2

1. **Complexifier les scénarios existants** : allonger et détailler les scénarios qui échouent (CT-008, CT-009, CT-011, CT-018, CT-023)
2. **Ajouter des scénarios insuffisants plus explicites** : forcer le modèle à reconnaître qu'il manque des informations
3. **Explorer des métriques d'incertitude** : analyser le champ `confidence` et le langage d'atténuation dans les `explanation`
4. **Tester le prompt engineering** : reformuler le prompt pour encourager la réponse "insuffisantes" quand le modèle hésite
5. **Implémenter les Phases B et C** : design factoriel (court/long) et conditions de réexamen

## Stack technique

Python · Anthropic API · Pandas · scikit-learn · Matplotlib

## Structure

```
cogni-test/
├── evaluation/
│   ├── main.py              # Script d'évaluation (appels API Claude)
│   ├── Analyse.py           # Analyse des résultats (confusion matrix, metrics)
│   ├── scenarios.json        # 30 scénarios de test
│   └── résultat.json         # Réponses brutes du modèle
└── README.md                 # Ce fichier
```
