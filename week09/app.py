
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="World Happiness Dashboard",
    page_icon="🌍",
    layout="wide"
)

# Title
st.title("🌍 World Happiness Dashboard")
st.caption("World Happiness Report 2023")

# Load dataset
DATA = Path(__file__).parent.parent / "data" / "world_happiness_2023.csv"
df = pd.read_csv(DATA)

# Rename columns
df.columns = [
    'Country', 'Region', 'Score', 'GDP',
    'Social_Support', 'Life_Expectancy',
    'Freedom', 'Generosity', 'Corruption'
]

# Sidebar filters
with st.sidebar:
    st.header("Filters")

    regions = ['All Regions'] + sorted(df['Region'].unique())

    selected_region = st.selectbox("Select Region", regions)

    top_n = st.slider("Show Top N Countries", 5, 25, 15)

# Filter data
filtered = df if selected_region == 'All Regions' else df[df['Region'] == selected_region]

top = filtered.nlargest(top_n, 'Score').sort_values('Score')

# KPI cards
col1, col2, col3 = st.columns(3)

col1.metric("Countries", len(filtered))

col2.metric(
    "Average Happiness",
    f"{filtered['Score'].mean():.2f}"
)

col3.metric(
    "Happiest Country",
    filtered.nlargest(1, 'Score')['Country'].values[0]
)

st.divider()

# Bar chart
st.subheader("Happiest Countries")

fig = px.bar(
    top,
    x='Score',
    y='Country',
    orientation='h',
    title=f"Top {top_n} Happiest Countries",
    template='plotly_white',
    height=600
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# Additional chart: GDP vs Happiness
st.subheader("GDP vs Happiness Score")

global_mean = df['Score'].mean()

scatter_data = filtered.copy()
scatter_data['Difference'] = scatter_data['Score'] - global_mean

fig2 = px.scatter(
    scatter_data,
    x='GDP',
    y='Score',
    color='Difference',
    hover_name='Country',
    color_continuous_scale='RdBu',
    color_continuous_midpoint=0,
    title="GDP per Capita vs Happiness Score",
    labels={
        'GDP': 'Logged GDP per capita',
        'Score': 'Happiness Score',
        'Difference': 'Difference from Global Average'
    }
)

fig2.add_annotation(
    x=0.02,
    y=0.98,
    xref='paper',
    yref='paper',
    text=f"Midpoint = 0 (Global Average: {global_mean:.2f})",
    showarrow=False,
    xanchor='left',
    yanchor='top',
    bgcolor='white'
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.caption("Built with Streamlit and Plotly")

if st.button("Send balloons!"):
    st.balloons()
