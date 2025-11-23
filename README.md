# MovieRec Lite — Système de recommandation de films

**Auteur :** KENFACK LEKANE FRANK  
**Objectif :** Projet pédagogique démontrant une chaîne complète Data Science : ingestion, nettoyage, modélisation (Item-based KNN), évaluation et déploiement minimal (Streamlit).  
**Dataset :** MovieLens 100k — https://grouplens.org/datasets/movielens/

---

## Contenu du projet
- `src/` : modules Python (chargement, prétraitement, modèle, recommandation, évaluation).
- `app.py` : application Streamlit pour tester les recommandations.
- `notebooks/01_exploration.md` : plan du notebook d'exploration.
- `CV_Kenfack_Lekane_Frank.md` : CV à joindre au dossier.
- `campus_france_notice.md` : notice explicative à joindre au dossier Campus France.

---

## Fonctionnalités démontrées
- Recommandations personnalisées (user-based / item-based hybrid simplifié)
- Recherche de films similaires
- Mini-interface interactive (Streamlit)
- Documentation et notice pour Campus France

---

## Installation (exécution locale)
1. Télécharger le dataset MovieLens 100k et le placer dans `data/ml-100k/` (u.data & u.item).  
   https://grouplens.org/datasets/movielens/100k/

2. Créer un environnement Python et installer dépendances :

```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
# venv\Scripts\activate       # Windows
pip install -r requirements.txt

3. Lancer l'application :

streamlit run app.py

Usage

Mode 1 : entrer un user_id (MovieLens 100k : 1–943) pour obtenir des recommandations.

Mode 2 : taper un titre partiel pour obtenir des films similaires.

Résultats attendus et rapport

Résumé des métriques (RMSE pour évaluation si séparé) et analyse de la diversité/novelty dans notebooks/.

Rapport synthétique (2 pages) expliquant la méthodologie, résultats, limites, et pistes d’amélioration.

Aide à la reproduction

Vérifier l’encodage lors du chargement (latin-1 recommandé pour u.item).

Pour des performances supérieures, utiliser MovieLens 1M et/ou algorithmes factorisation (SVD) / libraries spécialisées (Surprise, implicit).


