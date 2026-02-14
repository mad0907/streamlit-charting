import streamlit as st

st.set_page_config(layout="wide")
st.title("📊 Data Visualization Hub")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "2D Dashboard", "3D Dashboard"]
)

# -------- Navigation Logic --------
if page == "2D Dashboard":
    st.switch_page("dashboard.py")

elif page == "3D Dashboard":
    st.switch_page("mesh.py")

# -------- Home UI --------
else:
    st.subheader("Choose a Dashboard")

    col1, col2 = st.columns(2)

    # ---- 2D Tile ----
    with col1:
        st.markdown(
            """
            ### 📈 2D Analytics Dashboard
            Explore datasets with filters, KPIs,
            distributions and correlations.
            """
        )
        if st.button("Open 2D Dashboard"):
            st.switch_page("pages/dashboard.py")

    # ---- 3D Tile ----
    with col2:
        st.markdown(
            """
            ### 🧊 3D Visualization Dashboard
            Interact with scatter, surface,
            bubble and trajectory plots.
            """
        )
        if st.button("Open 3D Dashboard"):
            st.switch_page("pages/mesh.py")

    st.divider()
    st.info("Select from tiles or sidebar to begin.")
