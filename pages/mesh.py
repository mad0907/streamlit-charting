import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(layout="wide")
st.title("🔷 3D Analytics Dashboard")
st.sidebar.title("Navigation")
if st.sidebar.button("🏠 Home"):
    st.switch_page("home.py")
if st.sidebar.button("📈 2D Dashboard"):
    st.switch_page("dashboard.py")


st.sidebar.header("Controls")

num_points = st.sidebar.slider("Number of Points", 50, 500, 150)
noise = st.sidebar.slider("Noise Level", 0.0, 2.0, 0.5)

np.random.seed(42)

# Generate Dataset
x = np.linspace(-5, 5, num_points)
y = np.sin(x) + np.random.normal(0, noise, num_points)
z = np.cos(x) + np.random.normal(0, noise, num_points)

df = pd.DataFrame({
    "x": x,
    "y": y,
    "z": z,
    "category": np.random.choice(["A", "B", "C"], num_points),
    "size": np.random.randint(5, 20, num_points)
})

# -------------------------
# 3D Scatter
# -------------------------
scatter_fig = px.scatter_3d(
    df, x="x", y="y", z="z",
    color="category",
    title="3D Scatter"
)

# -------------------------
# 3D Line / Trajectory
# -------------------------
line_fig = go.Figure()
line_fig.add_trace(go.Scatter3d(
    x=df["x"], y=df["y"], z=df["z"],
    mode='lines',
    line=dict(width=4)
))
line_fig.update_layout(title="3D Line Path")

# -------------------------
# 3D Bubble Plot
# -------------------------
bubble_fig = px.scatter_3d(
    df, x="x", y="y", z="z",
    size="size",
    color="category",
    title="3D Bubble Plot"
)

# -------------------------
# 3D Surface
# -------------------------
grid_x = np.linspace(-5, 5, 50)
grid_y = np.linspace(-5, 5, 50)
grid_x, grid_y = np.meshgrid(grid_x, grid_y)
grid_z = np.sin(np.sqrt(grid_x**2 + grid_y**2))

surface_fig = go.Figure(data=[go.Surface(
    z=grid_z,
    x=grid_x,
    y=grid_y
)])
surface_fig.update_layout(title="3D Surface Wave")

# -------------------------
# Layout
# -------------------------
col1, col2 = st.columns(2)
col1.plotly_chart(scatter_fig, use_container_width=True)
col2.plotly_chart(line_fig, use_container_width=True)

col3, col4 = st.columns(2)
col3.plotly_chart(bubble_fig, use_container_width=True)
col4.plotly_chart(surface_fig, use_container_width=True)

st.success("Rotate • Zoom • Pan with Mouse 🖱️")
