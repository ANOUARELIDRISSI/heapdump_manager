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
