# Product Volume Calculator 📦

A Streamlit web app to upload Excel/CSV files and calculate product volume from:
- A single Size column (e.g., 10x20x30)
- Or separate Length, Width, Height columns

## Features
- Flexible header row selection
- Robust parsing for messy Excel data
- Exports to Excel and CSV
- Does not modify original files

## Tech Stack
- Python
- Streamlit
- Pandas

## How to Run
```bash
pip install streamlit pandas openpyxl
python -m streamlit run app.py
