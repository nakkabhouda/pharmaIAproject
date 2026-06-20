# 💊 PharmalA — Système Intelligent de Gestion Pharmaceutique avec API REST et Machine Learning

## 📖 Résumé du projet

PharmalA est une application web intelligente de gestion pharmaceutique intégrant une API REST et un modèle de Machine Learning.

Le système permet la gestion des médicaments, des ventes et du stock, tout en exposant des services de prédiction via une API développée avec Flask.

Un modèle Random Forest entraîné sur les données historiques est utilisé pour prédire la demande future et optimiser les réapprovisionnements.

---

## 🎯 Objectifs

- Automatiser la gestion des médicaments
- Réduire les erreurs humaines
- Assurer la traçabilité des opérations
- Améliorer le suivi du stock
- Anticiper les ruptures de stock
- Utiliser l’intelligence artificielle pour la prise de décision
- Exposer une API REST pour l’intégration du modèle de prédiction

---

## 🌟 Fonctionnalités principales

### 📊 Tableau de bord intelligent
- KPIs en temps réel :
  - Nombre total de médicaments
  - Stock global
  - Total des ventes
  - Indicateurs de performance et précision
  - Détection des risques de rupture

---

### 🔧 Système API REST
- Endpoint de prédiction individuelle
- Endpoint de recommandation de stock
- Endpoint de consultation des médicaments

---

### 🏥 Gestion des médicaments
- Ajout de nouveaux médicaments
- Mise à jour automatique du stock
- Modification du prix et de la catégorie
- Suppression complète (médicaments + ventes + mouvements)
- Recherche dynamique

---

### 💰 Gestion des ventes
- Enregistrement des ventes en temps réel
- Vérification automatique du stock
- Mise à jour automatique du stock
- Historique complet des ventes

---

### 📦 Suivi du stock
- Historique des mouvements de stock
- Types de mouvements :
  - IN (entrée)
  - SORTIE (vente)
- Date et heure de chaque opération

---

### 🤖 Module d’intelligence artificielle

Le système utilise un modèle de Machine Learning supervisé (Random Forest Regressor) pour prédire la demande future.

Si les données sont insuffisantes, une estimation basée sur la moyenne historique est utilisée (fallback intelligent).

---

## 🛠️ Technologies utilisées

### Backend
- Python
- Flask

### Base de données
- SQLite

### Frontend
- HTML5
- CSS3
- JavaScript

### Data Science & IA
- Pandas
- NumPy
- Scikit-Learn
- Joblib

---

## 🧠 Feature Engineering

- lag_1, lag_2, lag_3 → historique des ventes
- rolling_3, rolling_7 → moyennes mobiles
- date_num → transformation des dates
- day_of_week → saisonnalité hebdomadaire
- month → saisonnalité mensuelle

---

## 🔄 Pipeline ML

1. Extraction des données depuis SQLite
2. Nettoyage et agrégation des ventes
3. Feature engineering
4. Entraînement Random Forest par médicament
5. Évaluation avec MAE
6. Sauvegarde du modèle (model.pkl)

---

## 🌲 Modèle utilisé

```python
RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

```
---

## ⚙️ Architecture du projet

```
PharmalA/
│
├── app.py                  # Application Flask principale
├── init_db.py             # Initialisation base de données
├── pharmacy.db            # Base SQLite
├── model.pkl              # Modèle IA entraîné
│
├── templates/             # Interface utilisateur
│   ├── dashboard.html
│   ├── medicines.html
│   ├── sell_page.html
│   ├── login.html
│   ├── prediction.html
│   ├── stock_history.html
│   └── message.html
│
├── static/
│   ├── style.css
│   ├── script.js
```

---

## 🏗️ Architecture du système

Utilisateur
   ↓
Interface Web (Flask - HTML/CSS/JS)
   ↓
Backend Flask
   ↓
SQLite Database + Machine Learning (Random Forest)
   ↓
📡 API REST (exposition des données)
   ├── /api/medicines
   ├── /api/restock
   └── /api/predict/<id>

 ## 🔄 Workflow

Ajout médicament
      │
      ▼
Base SQLite
      │
      ▼
Vente réalisée
      │
      ▼
Mise à jour du stock
      │
      ▼
Historique stock
      │
      ▼
Données de ventes
      │
      ▼
Modèle IA
      │
      ▼
Prévision de demande
      │
      ▼
📡 API REST (exposition des résultats)
      │
      ├── /api/medicines
      ├── /api/restock
      └── /api/predict/<id>
---
## 🗄️ Base de données

### 📌 Tables principales :

#### medicines
- id
- name
- category
- price
- stock

#### sales
- id
- medicine_id
- quantity
- sale_date

#### stock_movements
- id
- medicine_id
- quantity
- type (IN / SORTIE)
- date

#### users
- id
- username
- password

---

## 🌐 Routes Web & API

---

## 🔹 Routes Web (Interface utilisateur)

### 🔐 Authentification
- `/login` → connexion utilisateur
- `/logout` → déconnexion

---

### 🏥 Médicaments
- `/medicines` → liste des médicaments
- `/add_medicine` → ajout / mise à jour médicament
- `/delete_medicine/<id>` → suppression

---

### 💰 Ventes
- `/sell/<id>` → effectuer une vente
- `/sell_page/<id>` → interface de vente

---

### 📦 Stock
- `/stock_history` → historique des mouvements

---

### 🤖 IA
- `/prediction` → prédiction de la demande

---

### 📊 Dashboard
- `/dashboard` → tableau de bord principal

---

### 🔧 Système
- `/suggest_medicines` → auto-complétion
- `/retrain` → réentraînement du modèle Machine Learning

---

## 🧠 Logique du modèle

Le système utilise un modèle de Machine Learning supervisé (Random Forest) pour prédire la demande future des médicaments.

Si les données sont insuffisantes, une estimation basée sur la moyenne historique est utilisée.

---

## 🔌 Endpoints API (REST)

### 📌 1. Liste des médicaments
GET /api/medicines

Retourne la liste complète des médicaments au format JSON.

---

### 📌 2. Prédiction de la demande
GET /api/predict/<medicine_id>

Retourne la demande prédite pour un médicament spécifique.

---

### 📌 Recommandation de réapprovisionnement
GET /api/restock

Retourne pour chaque médicament :
- stock actuel
- demande prédite
- quantité recommandée

---

### 📌 Prédiction individuelle
GET /api/predict/<medicine_id>

Retourne la demande prédite pour un médicament spécifique.

---

## 🧠 Logique métier du système

Lors d’une vente :

1. Vérification du stock disponible
2. Blocage si stock insuffisant
3. Mise à jour du stock
4. Enregistrement dans `sales`
5. Enregistrement dans `stock_movements`
6. Mise à jour du dashboard
7. Utilisation des nouvelles données pour améliorer les prédictions du modèle IA

---

## 📈 Évaluation du modèle

Le modèle de Machine Learning (Random Forest) est évalué afin de mesurer la précision des prédictions de demande.

- Métrique utilisée : **MAE (Mean Absolute Error)**
- Évaluation réalisée sur les données historiques de ventes
- Analyse des performances par médicament
- Utilisation des résultats pour améliorer la fiabilité du système de prévision
- Gestion des cas où les données sont insuffisantes (fallback basé sur la moyenne)

## 🚀 Installation

 ### 📥 1. Cloner le projet
```bash
git clone https://github.com/votre-repo/pharmala.git
cd pharmala

📦 2. Installer les dépendances
pip install flask pandas numpy scikit-learn joblib flasgger

🗄️ 3. Initialiser la base de données
python init_db.py

## 🌐 Accès application

```
http://127.0.0.1:5000
```

---

## 🔑 Compte par défaut

- Username : admin  
- Password : admin123  

---

## 👨‍💻 Auteur

Projet développé dans un cadre académique dans le cadre du module Machine Learning et Deep Learning du Master IT à la Faculté des Sciences de Rabat - Université Mohammed V de Rabat.

---

## 🧩 Compétences mises en œuvre

### 💻 Développement logiciel
- Architecture de type MVC
- Développement web avec Flask
- Gestion des routes et des sessions utilisateur
- Création d’interfaces web dynamiques

---

### 🗄️ Base de données
- Conception relationnelle
- Requêtes SQL
- Utilisation de SQLite

---

### 🤖 Intelligence artificielle
- Préparation et nettoyage des données
- Feature Engineering
- Machine Learning supervisé (Random Forest)
- Évaluation des modèles de prédiction

---

### ⚙️ Génie logiciel
- Documentation technique
- Gestion des erreurs
- Organisation modulaire du code
- Maintenance et amélioration du système

---

## 📊 Résultats obtenus

Le système permet :

- Gestion automatisée des médicaments
- Réduction des erreurs de stock
- Suivi complet des ventes
- Historique détaillé des mouvements de stock
- Prévision de la demande par médicament
- Aide à la décision pour le réapprovisionnement
- Exposition des données via une API REST

Le modèle Random Forest est évalué à l’aide de la métrique **MAE (Mean Absolute Error)** afin de mesurer la précision des prédictions.

---

## 📌 Conclusion

PharmalA est un système complet de gestion pharmaceutique intelligent combinant :

- Une application web fonctionnelle avec Flask
- Une base de données relationnelle (SQLite)
- Un module de Machine Learning prédictif
- Une API REST permettant l’intégration avec d’autres systèmes

Ce projet démontre la maîtrise de :

- Développement backend avec Flask
- Gestion de bases de données
- Machine Learning appliqué à des données réelles
- Conception d’API REST