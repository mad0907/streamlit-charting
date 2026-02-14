README.md
# Streamlit 2D & 3D Data Dashboards

This repository contains two lightweight interactive dashboards built using Streamlit and Python visualization libraries.

The objective is to demonstrate how traditional notebook-based data analysis can be converted into shareable web applications with minimal setup.

---

## Dashboards Included

### 1. 2D Analytics Dashboard (`dashboard.py`)
Features:
- Dataset filtering
- KPI metrics
- Scatter & distribution charts
- Correlation heatmap
- Box plots
- Interactive Altair visualizations

Purpose:
Transform a simple dataset into an exploratory analytics interface similar to lightweight BI tools.

---

### 2. 3D Visualization Dashboard (`mesh.py`)
Features:
- 3D Scatter plots
- 3D Surface visualization
- 3D Bubble charts
- Trajectory / line plots
- Interactive rotation, zoom, and pan

Purpose:
Explore multi-dimensional data and relationships that are difficult to interpret in 2D charts.

---

## Installation

Clone the repository:

```bash
git clone <repo-link>
cd <repo-folder>


Install dependencies:

pip install -r requirements.txt

Running the Dashboards

streamlit run home.py