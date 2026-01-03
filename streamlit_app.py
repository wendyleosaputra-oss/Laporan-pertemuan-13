import streamlit as st
import pandas as pd
import plotly.express as px
st.title("Customer Analytics Dashboard")
df = pd.read_csv("customers.csv")
st.write(df)
st.sidebar.header("Filter Data")
departments = st.sidebar.multiselect(
    "Pilih Departments",
    df["Department"].dropna().unique()
)
genders = st.sidebar.multiselect(
    "Pilih Gender",
    df["Gender"].dropna().unique()
)
st.sidebar.header("Filter Rentang Umur")
min_usia, max_usia = int(df["Age"].min()), int(df["Age"].max())
usia_range = st.sidebar.slider(
    "Usia",
    min_value=min_usia,
    max_value=max_usia,
    value=(min_usia, max_usia)
)
df_filtered = df[
    (df["Department"].isin(departments)) &
    (df["Gender"].isin(genders)) &
    (df["Age"].between(usia_range[0], usia_range[1]))
]
st.subheader("Data Tabel")
st.dataframe(df_filtered)
st.subheader("Visualisasi Statistik")
col1, col2 = st.columns(2)
with col1:
    st.subheader("Distribusi Gender")
    pie_gender = px.pie(
        df_filtered,
        names="Gender",
        color="Gender",
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    st.plotly_chart(pie_gender)
    with col2:
        st.subheader("Gaji Rata-rata per Department")
    salary_dept = (
        df_filtered
        .groupby("Department")["AnnualSalary"]
        .mean()
        .reset_index()
    )
    bar_salary = px.bar(
        salary_dept,
        x="Department",
        y="AnnualSalary",
        color="Department",
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    st.plotly_chart(bar_salary)
    
    st.subheader("Rata-rata Gaji Berdasarkan Usia")
    salary_age = (
    df_filtered
    .groupby("Age")["AnnualSalary"]
    .mean()
    .reset_index()
    .sort_values("Age")
)

line_age = px.line(
    salary_age,
    x="Age",
    y="AnnualSalary",
    markers=True
)

st.plotly_chart(line_age)

st.subheader("Tambahakn Chart Lainnya Versi Anda Sendiri!")
st.write("Untuk menambahkan chart lihat dan pahami struktur tabel data set file customers.csv")

# ==============================
# Grafik BARU: Rata-rata Gaji per Department
# ==============================

st.subheader("Rata-rata Gaji per Department")

avg_salary = df.groupby("Department")["AnnualSalary"].mean().reset_index()

fig_salary = px.bar(
    avg_salary,
    x="Department",
    y="AnnualSalary",
    title="Rata-rata Gaji per Department",
    labels={
        "AnnualSalary": "Gaji Tahunan",
        "Department": "Department"
    }
)

st.plotly_chart(fig_salary, use_container_width=True)

st.subheader("Distribusi Gender")

gender_count = df["Gender"].value_counts().reset_index()
gender_count.columns = ["Gender", "Jumlah"]

fig_gender = px.pie(
    gender_count,
    names="Gender",
    values="Jumlah",
    title="Distribusi Gender Karyawan"
)

st.plotly_chart(fig_gender)
st.subheader("Distribusi Umur Karyawan")

fig_age = px.histogram(
    df,
    x="Age",
    nbins=10,
    title="Distribusi Umur Karyawan"
)

st.plotly_chart(fig_age, use_container_width=True)
st.subheader("Jumlah Karyawan per Department")

dept_count = df["Department"].value_counts().reset_index()
dept_count.columns = ["Department", "Jumlah"]

fig_dept = px.bar(
    dept_count,
    x="Department",
    y="Jumlah",
    title="Jumlah Karyawan per Department"
)

st.plotly_chart(fig_dept, use_container_width=True)
st.subheader("Ringkasan Data")

col1, col2, col3 = st.columns(3)

col1.metric("Total Karyawan", len(df))
col2.metric("Rata-rata Umur", round(df["Age"].mean(), 1))
col3.metric("Rata-rata Gaji", f"{int(df['AnnualSalary'].mean()):,}")
