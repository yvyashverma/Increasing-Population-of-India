import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="India Population EDA",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        padding: 2rem;
        background: linear-gradient(90deg, #FF9933 0%, #FFFFFF 50%, #138808 100%);
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
    }
    .stApp {
        background-color: #f8f9fa;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🇮🇳 India Population Analysis Dashboard (1950-2023)</h1>', 
            unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    try:
        df_main = pd.read_csv('india_population_data.csv')
        df_state = pd.read_csv('india_state_population.csv')
        df_demo = pd.read_csv('india_demographics.csv')
        return df_main, df_state, df_demo
    except FileNotFoundError:
        st.error("Data files not found! Please run generate_population_data.py first.")
        st.stop()

df_main, df_state, df_demo = load_data()

# Sidebar
st.sidebar.header("🔍 Filter Options")

# Year range selector
year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=int(df_main['Year'].min()),
    max_value=int(df_main['Year'].max()),
    value=(1950, 2023)
)

# Filter data based on year range
df_main_filtered = df_main[(df_main['Year'] >= year_range[0]) & 
                           (df_main['Year'] <= year_range[1])]

# Metric selection for plotting
metric_options = ['Population_Millions', 'Growth_Rate', 'Birth_Rate', 
                  'Death_Rate', 'Literacy_Rate', 'Life_Expectancy']
selected_metric = st.sidebar.selectbox(
    "Select Metric to Analyze",
    metric_options
)

# State selection for state-wise analysis
states_available = df_state['State'].unique()
selected_states = st.sidebar.multiselect(
    "Select States for Comparison",
    states_available,
    default=['Uttar Pradesh', 'Maharashtra', 'Bihar', 'Tamil Nadu'][:4]
)

# Dashboard layout
col1, col2, col3, col4 = st.columns(4)

# Current population metrics
current_data = df_main_filtered.iloc[-1]
with col1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric(
        "Current Population",
        f"{current_data['Population_Millions']:.1f}M",
        f"{current_data['Population_Actual']:.0f}"
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric(
        "Growth Rate",
        f"{current_data['Growth_Rate']:.2f}%",
        f"Birth: {current_data['Birth_Rate']:.1f}, Death: {current_data['Death_Rate']:.1f}"
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric(
        "Life Expectancy",
        f"{current_data['Life_Expectancy']:.1f} years",
        f"Literacy: {current_data['Literacy_Rate']:.1f}%"
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    urban_rural = f"Urban: {current_data['Urban_Percentage']:.1f}%, Rural: {current_data['Rural_Percentage']:.1f}%"
    st.metric(
        "Urban/Rural Split",
        f"{current_data['Urban_Percentage']:.1f}% Urban",
        urban_rural
    )
    st.markdown('</div>', unsafe_allow_html=True)

# Main charts
st.markdown("---")
st.header("📈 Population Trends")

# Create two columns for charts
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    # Population growth over time
    fig_pop = px.line(
        df_main_filtered, 
        x='Year', 
        y='Population_Millions',
        title='India Population Growth (1950-2023)',
        labels={'Population_Millions': 'Population (Millions)', 'Year': 'Year'}
    )
    fig_pop.add_scatter(
        x=df_main_filtered['Year'],
        y=df_main_filtered['Population_Millions'],
        mode='markers',
        name='Data Points'
    )
    st.plotly_chart(fig_pop, use_container_width=True)

with chart_col2:
    # Selected metric over time
    fig_metric = px.line(
        df_main_filtered,
        x='Year',
        y=selected_metric,
        title=f'{selected_metric.replace("_", " ")} Trend',
        labels={selected_metric: selected_metric.replace("_", " "), 'Year': 'Year'}
    )
    st.plotly_chart(fig_metric, use_container_width=True)

# Demographic breakdown
st.markdown("---")
st.header("👥 Demographic Analysis")

demo_col1, demo_col2 = st.columns(2)

with demo_col1:
    # Age distribution pie chart for latest year
    latest_year = df_main_filtered['Year'].max()
    age_data = pd.DataFrame({
        'Age Group': ['Children (0-14)', 'Working Age (15-64)', 'Elderly (65+)'],
        'Percentage': [
            df_main_filtered[df_main_filtered['Year'] == latest_year]['Children_Percentage'].iloc[0],
            df_main_filtered[df_main_filtered['Year'] == latest_year]['Working_Age_Percentage'].iloc[0],
            df_main_filtered[df_main_filtered['Year'] == latest_year]['Elderly_Percentage'].iloc[0]
        ]
    })
    
    fig_age = px.pie(
        age_data,
        values='Percentage',
        names='Age Group',
        title=f'Age Distribution ({latest_year})'
    )
    st.plotly_chart(fig_age, use_container_width=True)

with demo_col2:
    # Gender distribution
    gender_data = pd.DataFrame({
        'Gender': ['Male', 'Female'],
        'Percentage': [
            df_main_filtered[df_main_filtered['Year'] == latest_year]['Male_Percentage'].iloc[0],
            df_main_filtered[df_main_filtered['Year'] == latest_year]['Female_Percentage'].iloc[0]
        ]
    })
    
    fig_gender = px.bar(
        gender_data,
        x='Gender',
        y='Percentage',
        title=f'Gender Distribution ({latest_year})',
        color='Gender',
        color_discrete_map={'Male': '#1E88E5', 'Female': '#FF69B4'}
    )
    st.plotly_chart(fig_gender, use_container_width=True)

# State-wise analysis
st.markdown("---")
st.header("🗺️ State-wise Population Analysis")

if selected_states:
    # Filter state data
    df_state_filtered = df_state[
        (df_state['State'].isin(selected_states)) & 
        (df_state['Year'] >= year_range[0]) & 
        (df_state['Year'] <= year_range[1])
    ]
    
    # State population trends
    fig_state = px.line(
        df_state_filtered,
        x='Year',
        y='Population_Millions',
        color='State',
        title='State-wise Population Trends',
        markers=True
    )
    st.plotly_chart(fig_state, use_container_width=True)
    
    # Population share comparison
    latest_state_year = df_state_filtered['Year'].max()
    df_state_latest = df_state_filtered[df_state_filtered['Year'] == latest_state_year]
    
    fig_share = px.bar(
        df_state_latest,
        x='State',
        y='Population_Share',
        title=f'Population Share by State ({latest_state_year})',
        color='State'
    )
    st.plotly_chart(fig_share, use_container_width=True)
else:
    st.info("👈 Please select states from the sidebar to view state-wise analysis")

# Detailed data table
st.markdown("---")
st.header("📊 Detailed Data Table")

# Display data table with filtering
with st.expander("Click to view detailed data"):
    # Column selector
    all_columns = df_main_filtered.columns.tolist()
    selected_columns = st.multiselect(
        "Select columns to display",
        all_columns,
        default=['Year', 'Population_Millions', 'Growth_Rate', 'Literacy_Rate', 'Life_Expectancy']
    )
    
    if selected_columns:
        st.dataframe(
            df_main_filtered[selected_columns].style.highlight_max(axis=0),
            use_container_width=True,
            hide_index=True
        )
    
    # Download button
    csv = df_main_filtered.to_csv(index=False)
    st.download_button(
        label="📥 Download data as CSV",
        data=csv,
        file_name=f"india_population_{year_range[0]}_{year_range[1]}.csv",
        mime="text/csv"
    )

# Key insights
st.markdown("---")
st.header("💡 Key Insights")

insight_col1, insight_col2, insight_col3 = st.columns(3)

with insight_col1:
    # Calculate total growth
    total_growth = ((df_main_filtered['Population_Millions'].iloc[-1] / 
                     df_main_filtered['Population_Millions'].iloc[0]) - 1) * 100
    st.info(f"📈 **Total Population Growth**: {total_growth:.1f}% increase from {year_range[0]} to {year_range[1]}")

with insight_col2:
    # Literacy improvement
    literacy_change = df_main_filtered['Literacy_Rate'].iloc[-1] - df_main_filtered['Literacy_Rate'].iloc[0]
    st.success(f"📚 **Literacy Improvement**: +{literacy_change:.1f}% increase in literacy rate")

with insight_col3:
    # Demographic dividend
    working_age_change = df_main_filtered['Working_Age_Percentage'].iloc[-1] - df_main_filtered['Working_Age_Percentage'].iloc[0]
    st.warning(f"👷 **Demographic Dividend**: Working age population changed by {working_age_change:.1f}%")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; padding: 1rem;'>
        <p>Data Source: Generated synthetic data based on India census trends | Dashboard created with Streamlit</p>
        <p>📊 Use the sidebar filters to explore different time periods and metrics</p>
    </div>
    """,
    unsafe_allow_html=True
)