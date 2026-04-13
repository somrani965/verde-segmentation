"""
Streamlit Application - Verde Segmentation Client RFM
Parapharmacie Verde - Application de segmentation client basée sur RFM et KMeans
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================================
# 🎨 CONFIGURATION PAGE & DESIGN VERDE
# ============================================================================

st.set_page_config(
    page_title="Verde - Segmentation Client",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé pour le design vert Verde
st.markdown("""
<style>
    * {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    body {
        background-color: #f9faf8;
    }
    
    [data-testid="stAppViewContainer"] {
        margin: 0;
        padding: 0;
    }
    
    [data-testid="stSidebar"] {
        display: none !important;
    }
    
    h1 {
        color: #2d6a4f !important;
        font-weight: 700;
        margin-top: 10px;
    }
    
    h2 {
        color: #2d6a4f !important;
        font-weight: 600;
    }
    
    h3 {
        color: #40916c !important;
        font-weight: 600;
    }
    
    .stButton>button {
        background-color: #40916c !important;
        color: white !important;
        border-radius: 6px;
        border: none;
        font-weight: 600;
        padding: 10px 20px;
    }
    
    .stButton>button:hover {
        background-color: #2d6a4f !important;
    }
    
    [data-testid="stMetric"] {
        background-color: white;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #40916c;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
    .header-container {
        background: linear-gradient(90deg, #2d6a4f 0%, #40916c 100%);
        color: white;
        padding: 15px 30px;
        border-radius: 0;
        margin: -20px -20px 20px -20px;
        box-shadow: 0 2px 10px rgba(45, 106, 79, 0.15);
    }
    
    .footer-container {
        background-color: #2d6a4f;
        color: #d8f3dc;
        padding: 20px 30px;
        margin: 40px -20px -20px -20px;
        text-align: center;
        border-top: 2px solid #40916c;
        font-size: 13px;
    }
    
    .footer-container {
        background: linear-gradient(90deg, #2d6a4f 0%, #40916c 100%);
        color: white;
        padding: 20px 30px;
        text-align: center;
        margin: 40px -20px -20px -20px;
        border-radius: 0;
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    hr {
        border: none;
        border-top: 1px solid #d8f3dc;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# 🔐 AUTHENTIFICATION AVEC SESSION_STATE
# ============================================================================

def init_session_state():
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'username' not in st.session_state:
        st.session_state.username = None

init_session_state()

def login_page():
    """Page de login"""
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col2:
        st.markdown("""
        <div style='text-align: center;'>
            <h1 style='color: #2d6a4f;'>💊 Verde</h1>
            <h3 style='color: #40916c;'>Segmentation Client RFM</h3>
            <p style='color: #666;'>Parapharmacie Verde - Application d'analyse client</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        username = st.text_input("👤 Nom d'utilisateur", placeholder="admin", key="login_user")
        password = st.text_input("🔐 Mot de passe", type="password", placeholder="••••", key="login_pass")
        
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("🔓 Connexion", use_container_width=True):
                if username == "admin" and password == "1234":
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.rerun()
                else:
                    st.error("❌ Identifiants invalides. Réessayez !")
        
        st.markdown("""
        <div style='margin-top: 40px; padding: 20px; background-color: #d8f3dc; border-radius: 10px; text-align: center;'>
            <p style='color: #1b4332; margin: 5px 0;'><strong>🔐 Identifiants de test :</strong></p>
            <p style='color: #2d6a4f; margin: 3px 0;'>Username: <code>admin</code></p>
            <p style='color: #2d6a4f; margin: 3px 0;'>Password: <code>1234</code></p>
        </div>
        """, unsafe_allow_html=True)

# ============================================================================
# 📊 NAMAGE DES SEGMENTS
# ============================================================================

CLUSTER_NAMES = {
    0: "📊 Clients Récents Occasionnels",
    1: "� Clients Dormants",
    2: "👑 Clients VIP - Forte Valeur",
    3: "📉 Clients Faible Valeur"
}

CLUSTER_MESSAGES = {
    0: """
    **Profil:** Clients ayant acheté récemment mais peu actifs.
    
    **Stratégie Marketing:**
    - Campagnes de conversion: Promotions incitatives
    - Email marketing: Offres produits best-sellers
    - Programme de loyauté: Points bonus
    - Relance progressive tous les 15 jours
    
    **Potentiel:** Croissance prometteuse
    """,
    
    1: """
    **Profil:** Clients inactifs depuis longtemps (dormants).
    
    **Stratégie Marketing:**
    - Campagne de réactivation: "On vous a manqué..."
    - Offres spéciales: Réductions attractives
    - Email ciblé: Nouveautés produits
    - Re-engagement: Fréquence basse (1x/mois)
    
    **Potentiel:** Faible mais peut être réactivé
    """,
    
    2: """
    **Profil:** Clients VIP générant l'essentiel du chiffre d'affaires.
    
    **Stratégie Marketing:**
    - Programme VIP Premium: Accès exclusif
    - Offres personnalisées: Produits haut de gamme
    - Événements spéciaux: Invitations privées
    - Service client premium: Support prioritaire
    
    **Potentiel:** À fidéliser absolument
    """,
    
    3: """
    **Profil:** Clients à faible valeur et peu rentables.
    
    **Stratégie Marketing:**
    - Marketing automatisé: Low-cost
    - Offres génériques: Promotions saisonnières
    - Fréquence réduite: 1x par trimestre
    - Recyclage: Vers autre segment via ciblage
    
    **Potentiel:** Rentabilité faible à améliorer
    """
}

CLUSTER_COLORS = {
    0: "#40916c",
    1: "#dc3545", 
    2: "#ff9500",
    3: "#17a2b8"
}

# ============================================================================
# 🧠 FONCTION DE PRÉDICTION
# ============================================================================

def load_models():
    """Charge les modèles sauvegardés"""
    try:
        scaler = joblib.load('scaler.pkl')
        kmeans = joblib.load('kmeans_model.pkl')
        return scaler, kmeans
    except FileNotFoundError:
        st.error("❌ Erreur : Modèles non trouvés. Exécutez prepare_model.py d'abord.")
        return None, None

def render_footer():
    """Crée un footer professionnel au bas de chaque page"""
    st.markdown("""
    <div style='background-color: #2d6a4f; color: #d8f3dc; padding: 20px 30px; margin: 40px -20px -20px -20px; text-align: center; border-top: 2px solid #40916c; font-size: 13px;'>
        <p style='margin: 0;'><strong>💚 Verde Parapharmacie</strong> | Segmentation Client RFM</p>
        <p style='margin: 8px 0 0 0;'>Votre parapharmacie de confiance | © 2026 Verde</p>
    </div>
    """, unsafe_allow_html=True)

def predict_segment(recency, frequency, monetary, panier_moyen, nb_produits, scaler, kmeans):
    """Prédit le segment pour un client"""
    
    # Applique log transformation dans l'ORDRE EXACT du training
    values_log = np.array([
        np.log1p(recency),
        np.log1p(frequency),
        np.log1p(monetary),
        np.log1p(panier_moyen),
        np.log1p(nb_produits)
    ]).reshape(1, -1)
    
    # Transform avec scaler (utilise l'ordre exact du training)
    values_scaled = scaler.transform(values_log)
    
    # Prédiction
    cluster = kmeans.predict(values_scaled)[0]
    
    # Calcul de confiance (distance au centroid le plus proche)
    distances = kmeans.transform(values_scaled)[0]
    min_distance = np.min(distances)
    # Confiance inversée : plus la distance est petite, plus on est confiant
    confidence = max(0, 100 - (min_distance * 15))
    
    return cluster, confidence

# ============================================================================
# 📱 NAVIGATION HEADER PROFESSIONNEL
# ============================================================================

if st.session_state.authenticated:
    # Initialiser page courante si nécessaire
    if "current_page" not in st.session_state:
        st.session_state.current_page = "🎯 Segmentation"
    
    # Header professionnel
    st.markdown("""
    <div style='background: linear-gradient(90deg, #2d6a4f 0%, #40916c 100%); padding: 12px 30px; border-radius: 0; margin: -20px -20px 25px -20px; box-shadow: 0 2px 10px rgba(45, 106, 79, 0.15);'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div style='font-size: 24px; font-weight: 700; color: white;'>💚 Verde</div>
            <div style='color: #d8f3dc; font-size: 14px;'>👤 {}</div>
        </div>
    </div>
    """.format(st.session_state.username), unsafe_allow_html=True)
    
    # Navigation buttons
    nav_col1, nav_col2, nav_col3, nav_col_logout = st.columns([1, 1, 1, 0.8])
    
    with nav_col1:
        if st.button("🎯 Segmentation", key="nav_seg", use_container_width=True):
            st.session_state.current_page = "🎯 Segmentation"
            st.rerun()
    
    with nav_col2:
        if st.button("📈 Analyses", key="nav_ana", use_container_width=True):
            st.session_state.current_page = "📈 Analyses"
            st.rerun()
    
    with nav_col3:
        if st.button("ℹ️ À Propos", key="nav_info", use_container_width=True):
            st.session_state.current_page = "ℹ️ À Propos"
            st.rerun()
    
    with nav_col_logout:
        if st.button("🔓 Logout", key="logout_btn", use_container_width=True):
            st.session_state.authenticated = False
            st.rerun()
    
    st.markdown("---")
    
    page = st.session_state.current_page
    
    # ========================================================================
    # 📄 PAGE 1 : SEGMENTATION CLIENT
    # ========================================================================
    
    if page == "🎯 Segmentation":
        scaler, kmeans = load_models()
        
        if scaler is None or kmeans is None:
            st.error("Modèles non disponibles.")
        else:
            st.title("🎯 Segmentation Client")
            
            # Formulaire
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                recency = st.number_input("Recency (jours)", min_value=0, value=30)
            
            with col2:
                frequency = st.number_input("Frequency", min_value=0, value=5)
            
            with col3:
                monetary = st.number_input("Monetary (DT)", min_value=0.0, value=500.0)
            
            with col4:
                panier_moyen = st.number_input("Panier Moyen (DT)", min_value=0.0, value=100.0)
            
            with col5:
                nb_produits = st.number_input("Nb Produits", min_value=0, value=20)
            
            st.markdown("")
            
            # Bouton
            if st.button("Analyser", use_container_width=True):
                cluster, confidence = predict_segment(
                    recency, frequency, monetary, panier_moyen, nb_produits,
                    scaler, kmeans
                )
                
                segment_name = CLUSTER_NAMES[cluster]
                segment_message = CLUSTER_MESSAGES[cluster]
                segment_color = CLUSTER_COLORS[cluster]
                
                # Résultat
                st.markdown("---")
                st.markdown("### Résultat")
                
                col_res1, col_res2 = st.columns([2, 1])
                
                with col_res1:
                    st.markdown(f"**Segment :** {segment_name}")
                    st.markdown(f"**Confiance :** {confidence:.1f}%")
                
                st.markdown("")
                
                # Metrics
                col1, col2, col3, col4, col5 = st.columns(5)
                with col1:
                    st.metric("Recency", f"{recency}j")
                with col2:
                    st.metric("Frequency", frequency)
                with col3:
                    st.metric("Monetary", f"{monetary:.0f}DT")
                with col4:
                    st.metric("Panier", f"{panier_moyen:.0f}DT")
                with col5:
                    st.metric("Produits", nb_produits)
                
                st.markdown("---")
                
                # Stratégie
                st.markdown("### Stratégie Marketing")
                st.markdown(segment_message)
                
                st.markdown("---")
                
                # Actions
                st.markdown("### Actions Recommandées")
                
                if cluster == 2:
                    st.success("VIP - Priorité Absolue")
                    st.write("• Envoyer offre exclusive immédiatement")
                    st.write("• Assigner account manager dédié")
                    st.write("• Proposer programme VIP Premium")
                elif cluster == 0:
                    st.info("À Convertir")
                    st.write("• Lancer campagne de conversion")
                    st.write("• Proposer promotion d'achat")
                    st.write("• Inciter à augmenter fréquence")
                elif cluster == 1:
                    st.warning("À Réactiver")
                    st.write("• Campagne 'On vous a manqué'")
                    st.write("• Offre spéciale réactivation")
                    st.write("• Email ciblé nouveautés")
                else:
                    st.info("À Développer")
                    st.write("• Marketing automatisé")
                    st.write("• Propositions low-cost")
                    st.write("• Tenter migration vers autre segment")
            
            render_footer()

    # ========================================================================
    # 📈 PAGE 2 : ANALYSES
    # ========================================================================
    
    elif page == "📈 Analyses":
        st.title("📈 Dashboard Analyse")
        
        # Charger données pour graphiques
        try:
            df = pd.read_csv('segmentation_clients_RFM.csv')
            
            # Charger les modèles et prédire
            scaler, kmeans = load_models()
            if scaler and kmeans:
                cols = ["Recency", "Frequency", "Monetary", "Panier_Moyen", "Nb_Produits"]
                
                # Preprocessing
                cols_log = []
                df_temp = df.copy()
                for col in cols:
                    df_temp[col + "_log"] = np.log1p(df_temp[col])
                    cols_log.append(col + "_log")
                
                df_scaled = scaler.transform(df_temp[cols_log])
                df['Cluster'] = kmeans.predict(df_scaled)
                
                # 1. Distribution des clusters
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### Distribution des Clients par Segment")
                    cluster_counts = df['Cluster'].value_counts().sort_index()
                    
                    fig, ax = plt.subplots(figsize=(8, 5))
                    colors = [CLUSTER_COLORS[i] for i in cluster_counts.index]
                    # Utiliser les noms sans emojis
                    segment_simple = {
                        0: "Recents Occasionnels",
                        1: "Dormants",
                        2: "Clients VIP",
                        3: "Faible Valeur"
                    }
                    labels = [segment_simple[i] for i in cluster_counts.index]
                    
                    bars = ax.bar(labels, cluster_counts.values, color=colors, edgecolor='white', linewidth=2)
                    
                    # Add value labels on bars
                    for bar in bars:
                        height = bar.get_height()
                        ax.text(bar.get_x() + bar.get_width()/2., height,
                                f'{int(height)}\n({height/len(df)*100:.1f}%)',
                                ha='center', va='bottom', fontweight='bold')
                    
                    ax.set_ylabel('Nombre de Clients', fontweight='bold')
                    ax.set_xlabel('Segment', fontweight='bold')
                    plt.xticks(rotation=15, ha='right')
                    ax.grid(axis='y', alpha=0.3)
                    st.pyplot(fig, use_container_width=True)
                
                # 2. Chiffre d'affaires par segment
                with col2:
                    st.markdown("### CA par Segment")
                    ca_by_cluster = df.groupby('Cluster')['Monetary'].sum()
                    
                    fig, ax = plt.subplots(figsize=(8, 5))
                    colors = [CLUSTER_COLORS[i] for i in ca_by_cluster.index]
                    segment_simple = {
                        0: "Recents Occasionnels",
                        1: "Dormants",
                        2: "Clients VIP",
                        3: "Faible Valeur"
                    }
                    labels = [segment_simple[i] for i in ca_by_cluster.index]
                    
                    bars = ax.bar(labels, ca_by_cluster.values, color=colors, edgecolor='white', linewidth=2)
                    
                    for bar in bars:
                        height = bar.get_height()
                        ax.text(bar.get_x() + bar.get_width()/2., height,
                                f'{height:.0f}DT\n({height/ca_by_cluster.sum()*100:.1f}%)',
                                ha='center', va='bottom', fontweight='bold', fontsize=9)
                    
                    ax.set_ylabel('Chiffre d\'Affaires (DT)', fontweight='bold')
                    ax.set_xlabel('Segment', fontweight='bold')
                    plt.xticks(rotation=15, ha='right')
                    ax.grid(axis='y', alpha=0.3)
                    st.pyplot(fig, use_container_width=True)
                
                st.markdown("---")
                
                # 3. Heatmap des profils (VALEURS BRUTES, PAS LOG)
                st.markdown("### Heatmap - Profil des Segments (valeurs brutes)")
                
                # Utiliser les valeurs brutes, pas les transformées
                cluster_profile = df.groupby("Cluster")[[
                    "Recency", "Frequency", "Monetary", "Panier_Moyen", "Nb_Produits"
                ]].mean()
                
                profile_norm = (cluster_profile - cluster_profile.min()) / (cluster_profile.max() - cluster_profile.min())
                
                fig, ax = plt.subplots(figsize=(12, 4))
                sns.heatmap(profile_norm, annot=cluster_profile.round(1), fmt=".1f",
                            cmap="RdYlGn", linewidths=0.5, cbar_kws={'label': 'Intensité'}, ax=ax)
                
                segment_simple = {
                    0: "Recents Occasionnels",
                    1: "Dormants",
                    2: "Clients VIP",
                    3: "Faible Valeur"
                }
                ax.set_yticklabels([segment_simple[i] for i in cluster_profile.index], rotation=0)
                st.pyplot(fig, use_container_width=True)
                
                st.markdown("---")
                
                # 4. Statistiques clés
                st.markdown("### Statistiques Cles")
                
                col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)
                
                with col_stat1:
                    st.metric("Total Clients", len(df))
                
                with col_stat2:
                    st.metric("CA Total", f"{df['Monetary'].sum():.0f}DT")
                
                with col_stat3:
                    vip_count = (df['Cluster'] == 2).sum()
                    st.metric("Clients VIP", f"{vip_count} ({vip_count/len(df)*100:.1f}%)")
                
                with col_stat4:
                    vip_ca = df[df['Cluster'] == 2]['Monetary'].sum()
                    st.metric("CA VIP", f"{vip_ca:.0f}DT ({vip_ca/df['Monetary'].sum()*100:.1f}%)")
        
        except FileNotFoundError:
            st.error("❌ Fichier segmentation_clients_RFM.csv non trouvé.")
        
        st.markdown("---")
        render_footer()

    # ========================================================================
    # ℹ️ PAGE 3 : À PROPOS
    # ========================================================================
    
    elif page == "ℹ️ À Propos":
        st.title("ℹ️ À Propos")
        
        st.markdown("""
        ## 🏥 Parapharmacie Verde
        
        **Verde** est une parapharmacie moderne spécialisée dans les produits de santé et bien-être.
        
        ### 🎯 Mission
        Offrir une expérience client personnalisée et de qualité grâce à l'analyse avancée du comportement client.
        
        ---
        
        ## 📊 Segmentation RFM - Qu'est-ce que c'est ?
        
        La méthode **RFM** (Recency, Frequency, Monetary) est un modèle d'analyse client basé sur 3 dimensions :
        
        ### 📅 **Recency** (Récence)
        - Combien de jours depuis le dernier achat ?
        - Plus la valeur est faible, plus le client est récent
        - Indicateur de : activité actuelle
        
        ### 🔄 **Frequency** (Fréquence)
        - Combien d'achats au total ?
        - Plus élevée = client fidèle
        - Indicateur de : engagement et loyauté
        
        ### 💰 **Monetary** (Valeur)
        - Combien a dépensé le client en total ?
        - Plus élevée = client rentable
        - Indicateur de : profitabilité
        
        ---
        
        ## 🧠 Machine Learning - KMeans Clustering
        
        **KMeans** est un algorithme qui :
        1. **Regroupe** les clients en clusters similaires
        2. **Identifie** automatiquement les patterns
        3. **Prédit** le segment de nouveaux clients
        
        ### 4 Segments Identifiés
        
        | Segment | Profil | Stratégie |
        |---------|--------|----------|
        | 👑 **VIP** | Forte valeur, clients réguliers | Fidélisation premium |
        | 📊 **Récents Occasionnels** | Acheteurs récents, peu actifs | Conversion & activation |
        | 😴 **Dormants** | Inactifs depuis longtemps | Réactivation ciblée |
        | 📉 **Faible Valeur** | Peu rentables | Optimisation marketing |
        
        ---
        
        ## 🚀 Fonctionnalités de l'Application
        
        ### 🎯 Segmentation Client
        - Entrez les données RFM d'un client
        - L'IA prédit automatiquement son segment
        - Recevez une stratégie marketing personnalisée
        
        ### 📈 Dashboard Analyse
        - Visualisez la distribution des clients
        - Analysez le CA par segment
        - Explorez les profils via heatmap
        
        ### 🔐 Sécurité
        - Authentification sécurisée (admin)
        - Session management avec Streamlit
        
        ---
        
        ## 💻 Architecture Technique
        
        - **Frontend**: [Streamlit](https://streamlit.io/) - Interface web interactive
        - **ML**: [Scikit-Learn](https://scikit-learn.org/) - KMeans, RobustScaler
        - **Data**: [Pandas](https://pandas.pydata.org/) - Manipulation de données
        - **Modèle**: KMeans k=4 clusters
        - **Preprocessing**: Log transformation + RobustScaler
        
        ---
        
        ## 📋 Cas d'Usage Métier
        
        ### Que faire avec cette segmentation ?
        
        ✅ **Marketing Ciblé**
        - Campagnes adaptées par segment
        - Réduction des coûts marketing
        
        ✅ **Fidélisation Client**
        - Programmes VIP pour clients haut-valeur
        - Réactivation des dormants
        
        ✅ **Optimisation CA**
        - Focus sur clients rentables
        - Migration de segments
        
        ✅ **Planification Commerciale**
        - Priorisation des efforts
        - Allocation de ressources
        
        ---
        
        ## 📞 Support
        
        Pour toute question : **support@verde.fr**
        
        **Verde** - Votre parapharmacie de confiance. 💊
        """)
        
        st.markdown("---")
        render_footer()

else:
    login_page()
