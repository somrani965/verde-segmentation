# 💊 Verde - Segmentation Client RFM

Application web de segmentation client basée sur **RFM (Recency, Frequency, Monetary)** et **KMeans Clustering**.

Parapharmacie Verde - Analyse client intelligente pour un marketing ciblé.

---

## 🚀 Installation & Démarrage

### 1️⃣ **Préparation (Une seule fois)**

Exécutez le script de préparation du modèle :

```bash
python prepare_model.py
```

✅ Cela va :
- Charger le CSV `segmentation_clients_RFM.csv`
- Appliquer le preprocessing (log + RobustScaler)
- Entraîner le modèle KMeans
- Sauvegarder les modèles : `scaler.pkl` et `kmeans_model.pkl`

### 2️⃣ **Lancer l'Application**

```bash
streamlit run app.py
```

✅ L'application s'ouvrira automatiquement dans le navigateur (http://localhost:8501)

---

## 🔐 Identifiants de Connexion

```
Username : admin
Password : 1234
```

---

## 📱 Fonctionnalités

### 🎯 Segmentation Client
- **Input** : Recency, Frequency, Monetary, Panier Moyen, Nb Produits
- **Output** : Cluster prédit + Stratégie marketing recommandée
- Preprocessing exact du modèle appliqué automatiquement

### 📈 Dashboard Analyse
- Distribution des clients par segment
- Chiffre d'affaires par segment
- Heatmap des profils clients
- Statistiques clés

### ℹ️ À Propos
- Documentation RFM
- Explication des 4 segments
- Architecture technique

### 🎨 Design
- Thème vert (Verde parapharmacie)
- Interface moderne et épurée
- Navigation intuitive

---

## 📋 Fichiers du Projet

```
📦 BI ML/
├── 📄 app.py                          # Application Streamlit principale
├── 📄 prepare_model.py                # Script préparation modèles
├── 📊 segmentation_clients_RFM.csv    # Données clients (à fournir)
├── 🧠 scaler.pkl                      # RobustScaler (généré)
├── 🤖 kmeans_model.pkl                # Modèle KMeans (généré)
└── 📖 README.md                       # Ce fichier
```

---

## 🧠 Architecture ML

### Preprocessing (Exactement comme le notebook)
1. **Log Transformation** : `np.log1p()`
2. **Scaling** : `RobustScaler()`

### Features
- Recency (jours depuis dernier achat)
- Frequency (nombre d'achats)
- Monetary (chiffre d'affaires)
- Panier Moyen (montant moyen)
- Nb Produits (variété)

### Modèle
- **Algorithm** : KMeans
- **Clusters** : 4 segments
- **Random State** : 42

### 4 Segments Résultants
| Cluster | Nom | Profil | Stratégie |
|---------|-----|--------|-----------|
| 0 | 📊 Récents Occasionnels | Acheteurs récents, peu actifs | Conversion |
| 1 | 👑 VIP | Forte valeur, fidèles | Fidélisation Premium |
| 2 | 😴 Dormants | Inactifs depuis longtemps | Réactivation |
| 3 | 📉 Faible Valeur | Peu rentables | Optimisation |

---

## 💻 Dépendances Python

```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
joblib>=1.3.0
matplotlib>=3.7.0
seaborn>=0.12.0
```

Installation complète :
```bash
pip install streamlit pandas numpy scikit-learn joblib matplotlib seaborn
```

---

## 🎯 Guide d'Utilisation

### Étape 1 : Préparation du modèle
```bash
python prepare_model.py
# Output : 
# ✅ 1000 clients chargés
# ✅ Log transformation appliquée
# ✅ RobustScaler appliqué
# ✅ KMeans entraîné (k=4)
# ✅ Modèles sauvegardés
```

### Étape 2 : Lancer l'app
```bash
streamlit run app.py
```

### Étape 3 : Connexion
- Username : `admin`
- Password : `1234`

### Étape 4 : Analyser un client
1. Allez à "🎯 Segmentation"
2. Entrez les données RFM
3. Cliquez "Analyser le Profil"
4. Recevez le segment et la stratégie marketing

---

## 📊 Exemple de Sortie

**Input :**
- Recency : 15 jours
- Frequency : 10 achats
- Monetary : 2000 €
- Panier Moyen : 200 €
- Nb Produits : 45

**Output :**
```
✅ Client Analysé
👑 Clients VIP - Forte Valeur
Confiance : 95.2%

Stratégie Marketing:
- Programme VIP Premium
- Offres personnalisées
- Événements spéciaux
- Service client premium
```

---

## 🎨 Design Verde

### Couleurs
- **Verde Primaire** : #2d6a4f (vert foncé)
- **Verde Light** : #40916c (vert clair)
- **Verde Pale** : #d8f3dc (vert pâle)
- **White** : #ffffff

### Style
- Interface minimaliste et propre
- Thème santé/parapharmacie
- Icônes et emojis légers

---

## 🔒 Sécurité

### Authentification
- Username/Password statique
- Session management avec `st.session_state`
- Stockage sécurisé via Streamlit

### session_state Utilisé
```python
st.session_state.authenticated  # Boolean
st.session_state.username       # String
```

---

## ⚠️ Troubleshooting

### ❌ "Modèles non trouvés"
→ Exécutez d'abord `prepare_model.py`

### ❌ "CSV non trouvé"
→ Assurez-vous que `segmentation_clients_RFM.csv` est dans le même dossier

### ❌ "Erreur lors de predict"
→ Vérifiez que le CSV a les colonnes : Recency, Frequency, Monetary, Panier_Moyen, Nb_Produits

### ❌ Port 8501 déjà utilisé
```bash
streamlit run app.py --server.port 8502
```

---

## 📈 Roadmap Future

- [ ] Intégration base de données SQL
- [ ] Export rapports PDF
- [ ] Upload CSV dynamique
- [ ] Réentraînement modèle auto
- [ ] Graphiques interactifs Plotly
- [ ] API REST FastAPI

---

## 👨‍💻 Développement

### Nouvelle feature ?
1. Modifiez `app.py`
2. Relancez Streamlit (refresh auto)

### Besoin de réentraîner le modèle ?
```bash
python prepare_model.py
# Les fichiers .pkl sont mis à jour
```

---

## 📞 Support

**Verde** - Parapharmacie
- 💊 Service client : support@verde.fr
- 🌐 Site : www.verde.fr
- 📞 Tél : +33 (0)1 XX XX XX XX

---

## 📄 Licence

© 2024 - Parapharmacie Verde - Tous droits réservés

---

## 🎯 Objectifs Business

Cette application permet à Verde de :

✅ **Segmenter** les clients automatiquement en 4 catégories
✅ **Identifier** les clients VIP et priorities
✅ **Personnaliser** les stratégies marketing
✅ **Optimiser** le ROI des campagnes
✅ **Fidéliser** les clients haut-valeur
✅ **Réactiver** les dormants
✅ **Réduire** les coûts marketing

---

**Bienvenue sur Verde - Segmentation Client RFM** 💊✨
