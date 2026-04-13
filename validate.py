"""
Script de validation - Vérifier que tout est prêt
Exécutez ceci avant de lancer l'app pour détecter les problèmes
"""

import sys
import os

def check(condition, message):
    """Affiche ✓ ou ✗"""
    if condition:
        print(f"  ✅ {message}")
        return True
    else:
        print(f"  ❌ {message}")
        return False

print("\n" + "="*70)
print("🔍 VALIDATION - Verde Segmentation Client")
print("="*70 + "\n")

all_ok = True

# 1. Python version
print("1️⃣  PYTHON")
py_version = sys.version_info
all_ok &= check(py_version.major >= 3 and py_version.minor >= 8, 
                f"Python 3.8+ (Actuel: {py_version.major}.{py_version.minor})")

# 2. Fichiers présents
print("\n2️⃣  FICHIERS")
files_required = {
    'app.py': 'Application principale',
    'prepare_model.py': 'Script préparation',
    'scaler.pkl': 'Scaler sauvegardé',
    'kmeans_model.pkl': 'Modèle KMeans',
    'segmentation_clients_RFM.csv': 'Données clients',
    'requirements.txt': 'Dépendances',
}

for file, desc in files_required.items():
    exists = os.path.isfile(file)
    all_ok &= check(exists, f"{file} ({desc})")

# 3. Libreries Python
print("\n3️⃣  LIBRERIES PYTHON")
libraries = {
    'streamlit': 'Streamlit',
    'pandas': 'Pandas',
    'numpy': 'NumPy',
    'sklearn': 'Scikit-learn',
    'joblib': 'Joblib',
    'matplotlib': 'Matplotlib',
    'seaborn': 'Seaborn',
}

for lib, name in libraries.items():
    try:
        __import__(lib)
        all_ok &= check(True, f"{name} ✓")
    except ImportError:
        all_ok &= check(False, f"{name} ✗ (Exécutez: pip install -r requirements.txt)")

# 4. Modèles chargeable
print("\n4️⃣  MODÈLES ML")
try:
    import joblib
    scaler = joblib.load('scaler.pkl')
    all_ok &= check(True, "Scaler chargeable")
except Exception as e:
    all_ok &= check(False, f"Scaler erreur: {str(e)[:50]}")

try:
    import joblib
    kmeans = joblib.load('kmeans_model.pkl')
    all_ok &= check(kmeans.n_clusters == 4, "KMeans k=4 ✓")
except Exception as e:
    all_ok &= check(False, f"KMeans erreur: {str(e)[:50]}")

# 5. Données CSV
print("\n5️⃣  DONNÉES")
try:
    import pandas as pd
    df = pd.read_csv('segmentation_clients_RFM.csv')
    
    expected_cols = ['Recency', 'Frequency', 'Monetary', 'Panier_Moyen', 'Nb_Produits']
    has_cols = all(col in df.columns for col in expected_cols)
    all_ok &= check(has_cols, f"CSV a les 5 colonnes ✓")
    all_ok &= check(len(df) > 0, f"CSV a {len(df)} clients ✓")
    
except Exception as e:
    all_ok &= check(False, f"CSV erreur: {str(e)[:50]}")

# 6. Test prédiction
print("\n6️⃣  TEST PRÉDICTION")
try:
    import joblib
    import numpy as np
    
    scaler = joblib.load('scaler.pkl')
    kmeans = joblib.load('kmeans_model.pkl')
    
    # Test input
    test_input = np.array([15, 10, 2000, 200, 45])
    test_log = np.log1p(test_input)
    test_scaled = scaler.transform([test_log])
    cluster = kmeans.predict(test_scaled)[0]
    
    all_ok &= check(cluster in [0, 1, 2, 3], f"Prédiction OK (Cluster {cluster}) ✓")
    
except Exception as e:
    all_ok &= check(False, f"Prédiction erreur: {str(e)[:50]}")

# Résultat final
print("\n" + "="*70)
if all_ok:
    print("✅ TOUT EST PRÊT ! Vous pouvez lancer l'app:")
    print("   streamlit run app.py")
else:
    print("⚠️  PROBLÈMES DÉTECTÉS - Voir au-dessus pour les fixes")

print("="*70 + "\n")
