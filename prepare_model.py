"""
Script de préparation du modèle KMeans + Scaler
Charge le CSV, applique le preprocessing et sauvegarde les modèles
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import RobustScaler
from sklearn.cluster import KMeans
import joblib
import os

# Charger les données
df_raw = pd.read_csv('segmentation_clients_RFM.csv')

print(f"✅ {len(df_raw)} clients chargés")

# Features principales
cols = ["Recency", "Frequency", "Monetary", "Panier_Moyen", "Nb_Produits"]

# 1. TRANSFORMATION LOG
cols_log = []
for col in cols:
    df_raw[col + "_log"] = np.log1p(df_raw[col])
    cols_log.append(col + "_log")

print(f"✅ Log transformation appliquée")

# 2. SCALING AVEC ROBUSTSCALER
scaler = RobustScaler()
df_scaled = scaler.fit_transform(df_raw[cols_log])

print(f"✅ RobustScaler appliqué")

# 3. ENTRAINEMENT KMEANS k=4
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans.fit(df_scaled)

print(f"✅ KMeans entraîné (k=4)")

# 4. SAUVEGARDE DES MODÈLES
joblib.dump(scaler, 'scaler.pkl')
joblib.dump(kmeans, 'kmeans_model.pkl')

print(f"✅ Modèles sauvegardés : scaler.pkl et kmeans_model.pkl")

# Prédictions et vérification
clusters_pred = kmeans.predict(df_scaled)
print(f"\n📊 Distribution des clusters :")
print(pd.Series(clusters_pred).value_counts().sort_index())
