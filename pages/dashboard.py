import streamlit as st
import pandas as pd
import altair as alt
from sklearn.datasets import load_iris

st.set_page_config(layout="wide")
st.title("🌸 Iris Data – Interactive Analytics Dashboard")
st.sidebar.title("Navigation")
if st.sidebar.button("🏠 Home"):
    st.switch_page("home.py")
if st.sidebar.button("🧊 3D Dashboard"):
    st.switch_page("mesh.py")


# -----------------------
# Load Data
# -----------------------
iris = load_iris(as_frame=True)
df = iris.frame
df['species'] = df['target'].map(dict(enumerate(iris.target_names)))

numeric_cols = df.select_dtypes(include='number').columns

# -----------------------
# Sidebar Filters
# -----------------------
st.sidebar.header("Filters")

species = st.sidebar.multiselect(
    "Select Species",
    df['species'].unique(),
    default=df['species'].unique()
)

x_axis = st.sidebar.selectbox("X Axis", numeric_cols, index=0)
y_axis = st.sidebar.selectbox("Y Axis", numeric_cols, index=1)

filtered = df[df['species'].isin(species)]

# -----------------------
# KPIs
# -----------------------
col1, col2, col3 = st.columns(3)
col1.metric("Total Records", len(filtered))
col2.metric("Avg Sepal Length", round(filtered['sepal length (cm)'].mean(), 2))
col3.metric("Avg Petal Length", round(filtered['petal length (cm)'].mean(), 2))

st.divider()

# -----------------------
# Scatter + Brush
# -----------------------
brush = alt.selection_interval()

scatter = alt.Chart(filtered).mark_circle(size=80).encode(
    x=x_axis,
    y=y_axis,
    color='species',
    tooltip=list(filtered.columns)
).add_params(brush).properties(
    height=400,
    title="Scatter Analysis"
)

# -----------------------
# Histogram
# -----------------------
hist = alt.Chart(filtered).mark_bar().encode(
    x=alt.X(x_axis, bin=True),
    y='count()',
    color='species'
).transform_filter(brush).properties(
    height=400,
    title="Distribution"
)

st.altair_chart(scatter | hist, use_container_width=True)

st.divider()

# -----------------------
# Box Plot
# -----------------------
box = alt.Chart(filtered).mark_boxplot(extent='min-max').encode(
    x='species',
    y=y_axis,
    color='species'
).properties(height=400, title="Box Plot Comparison")

st.altair_chart(box, use_container_width=True)

st.divider()

# -----------------------
# Correlation Heatmap
# -----------------------
corr = filtered[numeric_cols].corr().reset_index().melt('index')
corr.columns = ['Feature1', 'Feature2', 'Correlation']

heatmap = alt.Chart(corr).mark_rect().encode(
    x='Feature1',
    y='Feature2',
    color='Correlation',
    tooltip=['Correlation']
).properties(height=400, title="Correlation Heatmap")

st.altair_chart(heatmap, use_container_width=True)

st.divider()

# -----------------------
# Pair Plot Style View
# -----------------------
pair_chart = alt.Chart(filtered).mark_circle(size=40).encode(
    x='sepal width (cm)',
    y='petal width (cm)',
    color='species',
    tooltip=list(filtered.columns)
).interactive().properties(
    height=400,
    title="Feature Relationship View"
)

st.altair_chart(pair_chart, use_container_width=True)


