import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(
    page_title="Excel Data Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Excel Data Analyzer for Forecasting Readiness")

st.write("""
Upload an Excel file. The app will:

✅ Detect numerical columns

✅ Calculate Mean and Median

✅ Generate Histogram

✅ Check whether Mean and Median are close

✅ Suggest if the data may be suitable for forecasting
""")

uploaded_file = st.file_uploader(
    "Upload Excel File",
    type=["xlsx", "xls"]
)

if uploaded_file is not None:

    try:
        df = pd.read_excel(uploaded_file)

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        numeric_cols = df.select_dtypes(include=np.number).columns

        if len(numeric_cols) == 0:
            st.warning("No numerical columns found.")
        else:

            st.subheader("Statistical Analysis")

            results = []

            for col in numeric_cols:

                data = df[col].dropna()

                mean_val = data.mean()
                median_val = data.median()

                diff_percent = (
                    abs(mean_val - median_val)
                    / (abs(mean_val) + 1e-10)
                ) * 100

                if diff_percent <= 10:
                    forecast_comment = "✅ Mean and Median are close. Data may be suitable for forecasting."
                else:
                    forecast_comment = "⚠ Mean and Median differ significantly. Check skewness before forecasting."

                results.append({
                    "Column": col,
                    "Mean": round(mean_val, 3),
                    "Median": round(median_val, 3),
                    "Difference %": round(diff_percent, 2),
                    "Assessment": forecast_comment
                })

            results_df = pd.DataFrame(results)

            st.dataframe(results_df)

            st.subheader("Histograms")

            for col in numeric_cols:

                st.markdown(f"### {col}")

                fig, ax = plt.subplots(figsize=(8,4))

                ax.hist(
                    df[col].dropna(),
                    bins=20,
                    edgecolor='black'
                )

                ax.set_title(f"Histogram of {col}")
                ax.set_xlabel(col)
                ax.set_ylabel("Frequency")

                st.pyplot(fig)

    except Exception as e:
        st.error(f"Error reading file: {e}")
