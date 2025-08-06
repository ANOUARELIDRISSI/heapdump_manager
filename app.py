import streamlit as st
from datetime import date, timedelta
from backend import (
    list_files, get_total_size, get_file_details,
    search_files_by_date, delete_files_by_date,
    get_stats_by_instance_type_date, get_stats_by_instance_type_date_with_root
)

st.set_page_config(page_title="Heapdump Manager", layout="wide")
st.title("🗂️ Heapdump Manager")

HEAPDUMP_DIR = "heapdump"

# Onglets pour chaque fonctionnalité
tabs = st.tabs(["📂 Explorer", "📊 Taille totale", "📄 Détails fichier", "🔍 Recherche", "🗑️ Nettoyage", "📈 Statistiques"])

with tabs[0]:
    st.header("📂 Exploration du répertoire")
    files = list_files()
    if files:
        import pandas as pd
        df = pd.DataFrame(files, columns=["Chemin des fichiers"])
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("⚠️ Aucun fichier trouvé dans le répertoire.")

with tabs[1]:
    st.header("📊 Taille totale du répertoire heapdump")
    total_size = get_total_size()
    st.metric(label="Taille totale", value=f"{total_size / (1024*1024):.2f} MB")

with tabs[2]:
    st.header("📄 Informations détaillées d'un fichier")
    files = list_files()
    file_selected = st.selectbox("Sélectionner un fichier", files)
    if file_selected:
        details = get_file_details(file_selected)
        st.json(details)

with tabs[3]:
    st.header("🔍 Recherche de fichiers par date")
    col1, col2 = st.columns(2)
    with col1:
        date_debut = st.date_input("Date début", value=date(2025, 1, 1))
    with col2:
        date_fin = st.date_input("Date fin", value=date(2025, 7, 15))
    if st.button("Rechercher", type="primary"):
        results = search_files_by_date(HEAPDUMP_DIR, date_debut, date_fin)
        if results:
            st.success(f"✅ {len(results)} fichiers trouvés.")
            st.write(results)
        else:
            st.warning("⚠️ Aucun fichier trouvé pour cette période.")

with tabs[4]:
    st.header("🗑️ Suppression de fichiers par date")
    date_debut = st.date_input("Date début (suppression)", value=date(2025, 1, 1), key="clean_start")
    date_fin = st.date_input("Date fin (suppression)", value=date(2025, 7, 15), key="clean_end")
    if st.button("Supprimer", type="primary"):
        deleted = delete_files_by_date(HEAPDUMP_DIR, date_debut, date_fin)
        st.success(f"✅ {deleted} fichiers supprimés.")

with tabs[5]:
    st.header("📈 Statistiques des fichiers")
    options = ["Semaine passée", "Mois passé", "3 mois", "6 mois", "Année"]
    selected_option = st.selectbox("Sélectionner une période", options)

    today = date.today()
    if selected_option == "Semaine passée":
        date_debut = today - timedelta(weeks=1)
    elif selected_option == "Mois passé":
        date_debut = today - timedelta(days=30)
    elif selected_option == "3 mois":
        date_debut = today - timedelta(days=90)
    elif selected_option == "6 mois":
        date_debut = today - timedelta(days=180)
    elif selected_option == "Année":
        date_debut = today - timedelta(days=365)
    date_fin = today

    stats = get_stats_by_instance_type_date(date_debut, date_fin)
    stats_serializable = {str(k): v for k, v in stats.items()}
    st.write("### Statistiques globales")
    st.json(stats_serializable)

    stats = get_stats_by_instance_type_date_with_root(HEAPDUMP_DIR, date_debut, date_fin)
    stats_serializable = {str(k): v for k, v in stats.items()}
    st.write("### Statistiques détaillées")
    st.json(stats_serializable)
