import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Judul dashboard
st.title("Dashboard Regulasi Minol vs Tembakau")

# Load data
df = pd.read_csv("regulasi_minol_tembakau.csv")

# Tampilkan tabel
st.write("Data Regulasi:")
st.dataframe(df)

# Visualisasi bar chart
st.write("Jumlah Regulasi per Sektor:")
fig, ax = plt.subplots()
sns.countplot(data=df, x="Sector", ax=ax)
st.pyplot(fig)