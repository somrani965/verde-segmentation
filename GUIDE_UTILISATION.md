# 📱 GUIDE D'UTILISATION - VERDE SEGMENTATION CLIENT

## 🎯 Vue d'ensemble

Cette application permet d'analyser les profils clients RFM et de prédire leur segment automatiquement.

---

## 🚀 DÉMARRAGE

### Installation des dépendances
```bash
pip install -r requirements.txt
```

### Lancer l'application
```bash
streamlit run app.py
```
ou 
```bash
Double-clic sur RUN.bat (Windows)
```

L'application s'ouvrira à : **http://localhost:8501**

---

## 🔐 ÉTAPE 1 : CONNEXION

### Identifiants :
```
👤 Username : admin
🔐 Password : 1234
```

### Qu'est ce qui se passe ?
- Authentification stockée en session_state Streamlit
- Session sécurisée en client-side
- Boutton déconnexion dans la sidebar

---

## 🎯 ÉTAPE 2 : PAGE SEGMENTATION

### 📥 INPUTS - Entrez les données RFM du client :

#### 📅 Recency (jours)
- **Définition** : Combien de jours depuis le dernier achat ?
- **Plage** : 0 - 365+ jours
- **Exemple** : 15 jours = client récent
- **Conseil** : Plus faible = plus actif

#### 🔄 Frequency (nombre d'achats)
- **Définition** : Nombre total d'achats du client
- **Plage** : 0 - 100+ achats
- **Exemple** : 10 achats = client régulier
- **Conseil** : Plus élevé = plus fidèle

#### 💰 Monetary (€)
- **Définition** : Chiffre d'affaires total généré par le client
- **Plage** : 0 - 10000+ €
- **Exemple** : 2000 € = client rentable
- **Conseil** : Plus élevé = plus profitable

#### 🛒 Panier Moyen (€)
- **Définition** : Montant moyen par transaction
- **Calcul** : Monetary / Frequency
- **Exemple** : 200 € = panier confortable
- **Conseil** : Reflète le positionnement produit

#### 📦 Nb Produits
- **Définition** : Nombre de produits différents achetés
- **Plage** : 0 - 200+ produits
- **Exemple** : 45 produits = client diversifié
- **Conseil** : Plus élevé = moins de concentration

### 📤 OUTPUT - Résultat immédiat :

#### ✅ Segment Prédit
L'app affiche le segment dans une boîte colorée :
- 👑 **Clients VIP** (OR)
- 📊 **Clients Récents Occasionnels** (VERT)
- 😴 **Clients Dormants** (ROUGE)
- 📉 **Clients Faible Valeur** (BLEU)

#### 🎯 Stratégie Marketing
Message business personnalisé avec :
- Profil du client
- Actions recommandées
- Potentiel business
- Tactiques spécifiques

#### 📊 Metrics Récapitulatives
Cards affichant les 5 KPIs en un coup d'œil :
- Recency | Frequency | Monetary | Panier Moyen | Nb Produits

---

## 📈 ÉTAPE 3 : PAGE ANALYSES

### 📊 Distribution des Clients
**Graphique** : Bar chart par segment
- Nombre de clients par cluster
- Pourcentage de la base
- Couleurs Verde identiques

### 💰 Chiffre d'Affaires par Segment
**Graphique** : CA généré par chaque segment
- Mon CA : surtout des VIP
- % du total : concentration risque
- Permet priorisation

### 🔥 Heatmap des Profils
**Tableau** : Profil moyen des segments
- Montrer les différences
- Features : Recency, Frequency, Monetary, Panier_Moyen, Nb_Produits
- Code couleur : RdYlGn (rouge/jaune/vert)

### 📊 Statistiques Clés
4 Metrics principales :
1. Total Clients
2. CA Total (€)
3. Nombre VIP (%)
4. CA VIP (%)

---

## ℹ️ ÉTAPE 4 : PAGE À PROPOS

### Documentation Complète
- Qu'est-ce que RFM ?
- Explications de chaque dimension
- Architecture ML
- Segments détaillés
- Cas d'usage métier

### Cible : Comprendre la logique métier

---

## 💡 CAS D'USAGE PRATIQUES

### Cas 1 : Analyser un Client VIP
```
Input:
- Recency : 5 jours
- Frequency : 20 achats
- Monetary : 5000 €
- Panier_Moyen : 250 €
- Nb_Produits : 80

Output:
→ 👑 Clients VIP
→ "Fidélisation premium"
→ Action : Offre exclusive immédiatement
```

### Cas 2 : Client Dormant à Réactiver
```
Input:
- Recency : 180 jours
- Frequency : 2 achats
- Monetary : 150 €
- Panier_Moyen : 75 €
- Nb_Produits : 5

Output:
→ 😴 Clients Dormants
→ "Réactivation ciblée"
→ Action : Campagne win-back
```

### Cas 3 : Nouveau Client à Convertir
```
Input:
- Recency : 30 jours
- Frequency : 3 achats
- Monetary : 500 €
- Panier_Moyen : 160 €
- Nb_Produits : 12

Output:
→ 📊 Clients Récents Occasionnels
→ "Conversion & activation"
→ Action : Promotion d'achat
```

---

## 🔍 COMMENT FONCTIONNE LE PREPROCESSING

### Étape 1 : Log Transformation
```python
values_log = np.log1p([recency, frequency, monetary, panier_moyen, nb_produits])
```
**Pourquoi** : Normaliser les distributions asymétriques

### Étape 2 : RobustScaler
```python
values_scaled = scaler.transform(values_log)
```
**Pourquoi** : Réduire l'influence des outliers

### Étape 3 : Prédiction KMeans
```python
cluster = kmeans.predict(values_scaled)
segment = CLUSTER_NAMES[cluster]
```
**Pourquoi** : Assigner au cluster le plus proche

---

## ⚙️ PERSONNALISATION

### Modifier les stratégies marketing
Fichier : `app.py`
Section : `CLUSTER_MESSAGES`
```python
CLUSTER_MESSAGES[0] = "Votre stratégie ici..."
```

### Ajouter un 5e segment
1. Changer `n_clusters=5` dans `prepare_model.py`
2. Télécharger le modèle
3. Ajouter noms/couleurs/messages dans `app.py`
4. Relancer application

### Changer les couleurs Verde
Fichier : `app.py`
Section : CSS customisé
```python
--verde-primary: #2d6a4f; → Votre couleur
```

---

## 📊 INTÉGRATION DONNÉES

### Charger CVS personnalisé
1. Format requis : Recency, Frequency, Monetary, Panier_Moyen, Nb_Produits
2. Placer : même dossier que app.py
3. Nom : `segmentation_clients_RFM.csv`
4. Exécuter : `prepare_model.py`
5. Relancer app

### Récupérer données de SQL
Voir `prepare_model.py` ligne 5-25 (code SQL)

---

## 🐛 DEBUGGING

### Vérifier le modèle
```bash
python -c "import joblib; print(joblib.load('kmeans_model.pkl'))"
```

### Vérifier les données
```bash
python -c "import pandas as pd; print(pd.read_csv('segmentation_clients_RFM.csv').head())"
```

### Logs Streamlit
Terminal affiche tous les logs. Cherchez `ERROR` ou `WARNING`.

---

## 📞 PROBLÈMES FRÉQUENTS

### ❌ "Authenticated = denied"
→ Username/Password incorrect (admin / 1234)

### ❌ "Modèles non trouvés"
→ Exécutez `prepare_model.py` d'abord

### ❌ "CSV not found"
→ Vérifiez nom du fichier exactement

### ❌ "Port déjà utilisé"
→ `streamlit run app.py --server.port 8502`

### ❌ "Erreur prédiction"
→ Vérifiez format des inputs (nombres positifs)

---

## 📚 RESSOURCES

- 📖 README.md : Documentation complète
- 🚀 QUICK_START.txt : Démarrage rapide
- 💡 Cette guide : Utilisation détaillée
- 📊 EXEMPLE_DONNEES.csv : Format de données

---

## ✅ CHECKLIST DE READINESS

- [ ] Python 3.8+ installé
- [ ] Dépendances : `pip install -r requirements.txt`
- [ ] Fichier CSV présent
- [ ] `prepare_model.py` exécuté (modèles générés)
- [ ] `.pkl` files visibles
- [ ] Streamlit testé : `streamlit run app.py`
- [ ] Connexion OK (admin/1234)
- [ ] Pages accessibles (Segmentation/Analyses/À Propos)

---

## 🎉 C'est prêt !

Votre application Verde est fonctionnelle et prête à segmenter les clients. 💊
