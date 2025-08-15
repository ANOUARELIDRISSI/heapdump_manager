<<<<<<< HEAD
import os
import json
import streamlit as st
from datetime import datetime, timedelta
import pandas as pd
from ftplib import FTP
from email.mime.text import MIMEText
import smtplib

ROOT = "heapdump"
CREDENTIALS_FILE = "credentials.json"

# Helper functions
def list_files_by_date(start_date, end_date):
    files = []
    for root, _, filenames in os.walk(ROOT):
        for filename in filenames:
            filepath = os.path.join(root, filename)
            mtime = datetime.fromtimestamp(os.path.getmtime(filepath)).date()
            if start_date <= mtime <= end_date:
                files.append({
                    "Path": filepath,
                    "Size (KB)": os.path.getsize(filepath) // 1024,
                    "Last Modified": mtime.strftime("%Y-%m-%d")
                })
    return pd.DataFrame(files)

def calculate_total_size():
    total_size = 0
    for root, _, filenames in os.walk(ROOT):
        for filename in filenames:
            filepath = os.path.join(root, filename)
            total_size += os.path.getsize(filepath)
    return total_size // (1024 * 1024)  # Return size in MB

def generate_report():
    report_data = []
    for root, _, filenames in os.walk(ROOT):
        for filename in filenames:
            filepath = os.path.join(root, filename)
            instance = os.path.basename(os.path.dirname(root))
            typ = filename.split("_")[0]
            mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
            report_data.append({
                "Instance": instance,
                "Type": typ,
                "Path": filepath,
                "Last Modified": mtime.strftime("%Y-%m-%d %H:%M:%S")
            })
    return pd.DataFrame(report_data)

def simulate_ftp_deposit():
    ftp = FTP("ftp.example.com")
    ftp.login("ftp_user", "ftp_password")
    for root, _, filenames in os.walk(ROOT):
        for filename in filenames:
            filepath = os.path.join(root, filename)
            with open(filepath, "rb") as file:
                ftp.storbinary(f"STOR {filename}", file)
    ftp.quit()

def send_email_alert(subject, body, to_email):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = "your_email@example.com"
    msg["To"] = to_email
    with smtplib.SMTP("smtp.example.com", 587) as server:
        server.starttls()
        server.login("your_email@example.com", "your_password")
        server.sendmail("your_email@example.com", to_email, msg.as_string())

def load_credentials():
    if os.path.exists(CREDENTIALS_FILE):
        with open(CREDENTIALS_FILE, "r") as file:
            return json.load(file)
    return {}

def save_credentials(credentials):
    with open(CREDENTIALS_FILE, "w") as file:
        json.dump(credentials, file)

# Authentication
def signup():
    st.subheader("Sign Up")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Sign Up"):
        credentials = load_credentials()
        if username in credentials:
            st.error("Username already exists.")
        else:
            credentials[username] = password
            save_credentials(credentials)
            st.success("Sign up successful. Please log in.")

def login():
    st.subheader("Log In")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Log In"):
        credentials = load_credentials()
        if username in credentials and credentials[username] == password:
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.success("Logged in successfully.")
        else:
            st.error("Invalid username or password.")

# Main application
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    st.sidebar.title("Authentication")
    auth_action = st.sidebar.radio("Choose an action", ["Log In", "Sign Up"])
    if auth_action == "Log In":
        login()
    elif auth_action == "Sign Up":
        signup()
else:
    st.sidebar.title(f"Welcome, {st.session_state['username']}")
    action = st.sidebar.selectbox("Choose an action", [
        "Browse Files", "Delete Files", "Show Total Size", "Generate Report",
        "Simulate FTP Deposit", "Send Email Alert"
    ])

    if action == "Browse Files":
        st.header("Browse Files")
        start_date = st.date_input("Start Date", datetime.now().date() - timedelta(days=30))
        end_date = st.date_input("End Date", datetime.now().date())
        files_df = list_files_by_date(start_date, end_date)
        if not files_df.empty:
            st.write(f"Found {len(files_df)} files:")
            st.dataframe(files_df)
        else:
            st.write("No files found in the specified date range.")

    elif action == "Delete Files":
        st.header("Delete Files")
        start_date = st.date_input("Start Date", datetime.now().date() - timedelta(days=30))
        end_date = st.date_input("End Date", datetime.now().date())
        files_df = list_files_by_date(start_date, end_date)
        if not files_df.empty:
            st.write(f"Found {len(files_df)} files:")
            selected_file = st.selectbox("Select a file to delete", files_df["Path"].tolist())
            if st.button("Delete Selected File"):
                if os.path.exists(selected_file):
                    os.remove(selected_file)
                    st.success(f"File {selected_file} deleted successfully.")
                else:
                    st.error("File not found.")
            if st.button("Delete All Files"):
                for file_path in files_df["Path"].tolist():
                    if os.path.exists(file_path):
                        os.remove(file_path)
                st.success(f"Deleted {len(files_df)} files.")
        else:
            st.write("No files found in the specified date range.")

    elif action == "Show Total Size":
        st.header("Total Repository Size")
        total_size = calculate_total_size()
        st.write(f"The total size of the repository is {total_size} MB.")

    elif action == "Generate Report":
        st.header("Generate Report")
        report_df = generate_report()
        if not report_df.empty:
            st.dataframe(report_df)
            st.download_button(
                label="Download Report as CSV",
                data=report_df.to_csv(index=False),
                file_name="heapdump_report.csv",
                mime="text/csv"
            )
        else:
            st.write("No data available for the report.")

    elif action == "Simulate FTP Deposit":
        st.header("Simulate FTP Deposit")
        if st.button("Start FTP Deposit"):
            simulate_ftp_deposit()
            st.success("FTP deposit simulation completed.")

    elif action == "Send Email Alert":
        st.header("Send Email Alert")
        to_email = st.text_input("Recipient Email")
        if st.button("Send Alert"):
            send_email_alert("Heapdump Alert", "New files have been deposited.", to_email)
            st.success("Alert sent successfully.")
=======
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
>>>>>>> 3ddf6872c9a239d78f87fa35ddd7a8dd62945b57
