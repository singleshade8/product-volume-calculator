import streamlit as st
import pandas as pd
import re
import io
from pathlib import Path

st.set_page_config(page_title="Product Volume Calculator", layout="centered")

st.title("📦 Product Volume Calculator")
st.write("Upload an Excel/CSV file. Supports both single Size column and separate Length/Width/Height columns.")

uploaded_file = st.file_uploader("Upload Excel or CSV", type=["xlsx", "csv"])

def parse_size_text(size_str):
    if pd.isna(size_str):
        return None
    s = str(size_str).lower()
    nums = re.findall(r"\d+(?:\.\d+)?", s)
    if len(nums) < 3:
        return None
    try:
        l, w, h = map(float, nums[:3])
        return l * w * h
    except:
        return None

def clean_numeric(col):
    return (
        col.astype(str)
           .str.replace(",", "", regex=False)
           .str.extract(r"(\d+(?:\.\d+)?)", expand=False)
           .astype(float)
    )

def safe_display(df):
    df2 = df.copy()
    for col in df2.columns:
        if df2[col].dtype == "object":
            df2[col] = df2[col].astype(str)
    return df2

if uploaded_file is not None:
    header_row = st.number_input(
        "Header row number (0-based). Example: 4 means 5th row is header",
        min_value=0,
        value=0,
        step=1
    )

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file, header=header_row)
    else:
        df = pd.read_excel(uploaded_file, header=header_row)

    st.subheader("📄 Uploaded Data (Preview)")
    st.dataframe(safe_display(df), width="stretch")

    mode = st.radio(
        "How is size provided in this file?",
        ["Single Size column (e.g., 10x20x30)", "Three separate columns (Length, Width, Height)"]
    )

    df_out = None  # will hold processed df

    if mode == "Single Size column (e.g., 10x20x30)":
        size_col = st.selectbox("Select Size/Dimension column", df.columns.tolist())

        if st.button("➕ Calculate Volume"):
            df_out = df.copy()
            df_out["Volume"] = df_out[size_col].apply(parse_size_text)

    else:
        cols = df.columns.tolist()
        col_l = st.selectbox("Select Length column", cols)
        col_w = st.selectbox("Select Width column", cols)
        col_h = st.selectbox("Select Height column", cols)

        if st.button("➕ Calculate Volume"):
            df_out = df.copy()
            df_out[col_l] = clean_numeric(df_out[col_l])
            df_out[col_w] = clean_numeric(df_out[col_w])
            df_out[col_h] = clean_numeric(df_out[col_h])
            df_out["Volume"] = df_out[col_l] * df_out[col_w] * df_out[col_h]

    if df_out is not None:
        st.subheader("📐 Result (with Volume)")
        st.dataframe(safe_display(df_out), width="stretch")
        st.success("Volume column added successfully!")

        # ---- Download Excel copy ----
        excel_buf = io.BytesIO()
        with pd.ExcelWriter(excel_buf, engine="openpyxl") as writer:
            df_out.to_excel(writer, index=False)

        st.download_button(
            label="⬇️ Download Excel (Copy)",
            data=excel_buf.getvalue(),
            file_name="output_with_volume.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        # ---- Download CSV copy ----
        csv_data = df_out.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download CSV (Copy)",
            data=csv_data,
            file_name="output_with_volume.csv",
            mime="text/csv"
        )

        # ---- Save copy in app folder (local use) ----
        if st.button("💾 Save copy in app folder"):
            save_path = Path.cwd() / "output_with_volume.xlsx"
            df_out.to_excel(save_path, index=False)
            st.info(f"Saved copy in app folder:\n{save_path}")
