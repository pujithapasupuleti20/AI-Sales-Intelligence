import pandas as pd
from pathlib import Path
def load_data(file_path):
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    extension = file_path.suffix.lower()
    if extension == ".csv":
        df = pd.read_csv(file_path)
    elif extension in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format")
    if df.empty:
        raise ValueError("Uploaded dataset is empty")
    return df
# New function for Streamlit uploads
def load_uploaded_data(uploaded_file):
    extension = Path(uploaded_file.name).suffix.lower()
    uploaded_file.seek(0)
    if extension == ".csv":
        df = pd.read_csv(uploaded_file)
    elif extension in [".xlsx", ".xls"]:
        df = pd.read_excel(uploaded_file)
    else:
        raise ValueError("Unsupported file format")
    if df.empty:
        raise ValueError("Uploaded dataset is empty")
    return df
