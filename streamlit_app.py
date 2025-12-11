import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
from sklearn.metrics import classification_report, confusion_matrix, mean_squared_error, r2_score, silhouette_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression, LinearRegression
import warnings
warnings.filterwarnings('ignore')

# Try to import OpenAI
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# Page configuration
st.set_page_config(
    page_title="Shelter Forecast Analytics",
    page_icon="🐾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stAlert {
        padding: 1rem;
        margin: 1rem 0;
    }
    h1 {
        color: #2E86AB;
        padding-bottom: 1rem;
    }
    h2 {
        color: #A23B72;
        padding-top: 2rem;
        border-top: 2px solid #f0f2f6;
        margin-top: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'economic_data' not in st.session_state:
    st.session_state.economic_data = None
if 'adoption_data' not in st.session_state:
    st.session_state.adoption_data = None
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = {}
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Header
st.title("🐾 Shelter Forecast Analytics")
st.markdown("**Predictive Analytics for Animal Shelters | Powered by Real Data**")
st.divider()

# Sidebar - Info only
with st.sidebar:
    st.markdown("### About")
    st.info("""
    This application provides comprehensive data mining and predictive analytics 
    for animal shelter operations, combining economic indicators with adoption data.
    
    **🤖 Now with AI-Powered Insights!**
    
    **Scroll down** to access all analysis sections:
    - 📤 Data Upload
    - 🤖 AI-Powered Insights (NEW!)
    - 🔍 Classification
    - 🎯 Clustering
    - 📈 Prediction
    - 🔍 Pattern Analysis
    - 🏠 Shelter Forecast
    """)
    
    if st.session_state.economic_data is not None:
        st.success(f"✅ Economic Data Loaded")
    if st.session_state.adoption_data is not None:
        st.success(f"✅ Adoption Data Loaded")
    
    # OpenAI API Key input
    st.divider()
    st.markdown("### 🔑 OpenAI Configuration")
    api_key = st.text_input("Enter OpenAI API Key", type="password", help="Required for AI-powered insights")
    if api_key:
        st.session_state.openai_api_key = api_key
        st.success("✅ API Key Set")

# ==================== SECTION 1: DATA UPLOAD ====================
st.header("📤 Data Upload & Preview")
st.markdown("Upload your datasets to begin analysis. Both CSV and JSON formats are supported.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Economic Data")
    st.markdown("*Yahoo Finance Data: Inflation, unemployment, income trends*")
    economic_file = st.file_uploader("Upload Economic Data (CSV)", type=['csv'], key='economic')
    
    if economic_file is not None:
        st.session_state.economic_data = pd.read_csv(economic_file)
        st.success(f"✅ Loaded: {economic_file.name}")
        
        with st.expander("📋 Preview Economic Data"):
            st.dataframe(st.session_state.economic_data.head(10))
            
            metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
            with metrics_col1:
                st.metric("Rows", len(st.session_state.economic_data))
            with metrics_col2:
                st.metric("Columns", len(st.session_state.economic_data.columns))
            with metrics_col3:
                st.metric("Missing Values", st.session_state.economic_data.isnull().sum().sum())

with col2:
    st.subheader("💚 Adoption Data")
    st.markdown("*Historical Shelter Data: Intake & adoption records*")
    adoption_file = st.file_uploader("Upload Adoption Data (CSV)", type=['csv'], key='adoption')
    
    if adoption_file is not None:
        st.session_state.adoption_data = pd.read_csv(adoption_file)
        st.success(f"✅ Loaded: {adoption_file.name}")
        
        with st.expander("📋 Preview Adoption Data"):
            st.dataframe(st.session_state.adoption_data.head(10))
            
            metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
            with metrics_col1:
                st.metric("Rows", len(st.session_state.adoption_data))
            with metrics_col2:
                st.metric("Columns", len(st.session_state.adoption_data.columns))
            with metrics_col3:
                st.metric("Missing Values", st.session_state.adoption_data.isnull().sum().sum())

# Combined data info
if st.session_state.economic_data is not None and st.session_state.adoption_data is not None:
    st.success("🎉 Both datasets loaded! All analysis sections below are now available.")

st.divider()

# ==================== SECTION 2: DASHBOARD & FORECASTS ====================
st.header("📊 Dashboard: Risk Score & Next Month Forecast")

if st.session_state.adoption_data is None:
    st.warning("⚠️ Please upload adoption data above to use this section.")
else:
    df = st.session_state.adoption_data.copy()
    
    if st.button("🚀 Generate Dashboard", type="primary", key='generate_dashboard'):
        with st.spinner("Generating risk scores and forecasts..."):
            try:
                # ========== RISK SCORE CALCULATION ==========
                st.subheader("⚠️ Risk Assessment")
                
                # Calculate various risk factors
                if 'capacity_utilization' in df.columns:
                    avg_capacity = df['capacity_utilization'].mean()
                    capacity_risk = min(100, (avg_capacity / 100) * 100)
                else:
                    capacity_risk = 50
                
                if 'adoption_rate' in df.columns:
                    avg_adoption_rate = df['adoption_rate'].mean()
                    adoption_risk = max(0, 100 - avg_adoption_rate)
                else:
                    adoption_risk = 50
                
                if 'euthanasia' in df.columns:
                    avg_euthanasia = df['euthanasia'].mean()
                    euthanasia_risk = min(100, (avg_euthanasia / 10) * 100)
                else:
                    euthanasia_risk = 20
                
                # Overall Risk Score (weighted average)
                overall_risk = (capacity_risk * 0.4 + adoption_risk * 0.4 + euthanasia_risk * 0.2)
                
                # Display Risk Scores
                risk_col1, risk_col2, risk_col3, risk_col4 = st.columns(4)
                
                with risk_col1:
                    risk_color = "🔴" if overall_risk > 70 else "🟡" if overall_risk > 40 else "🟢"
                    st.metric("Overall Risk Score", f"{risk_color} {overall_risk:.1f}/100")
                
                with risk_col2:
                    st.metric("Capacity Risk", f"{capacity_risk:.1f}%", 
                             delta=f"{avg_capacity:.1f}% utilized" if 'capacity_utilization' in df.columns else None)
                
                with risk_col3:
                    st.metric("Adoption Risk", f"{adoption_risk:.1f}%",
                             delta=f"{avg_adoption_rate:.1f}% rate" if 'adoption_rate' in df.columns else None,
                             delta_color="inverse")
                
                with risk_col4:
                    if 'euthanasia' in df.columns:
                        st.metric("Euthanasia Risk", f"{euthanasia_risk:.1f}%",
                                 delta=f"{avg_euthanasia:.1f} avg/month")
                
                # Risk interpretation
                if overall_risk > 70:
                    st.error("🔴 **HIGH RISK**: Immediate action needed! Shelter is at critical capacity with low adoption rates.")
                elif overall_risk > 40:
                    st.warning("🟡 **MEDIUM RISK**: Monitor closely. Consider increasing adoption events.")
                else:
                    st.success("🟢 **LOW RISK**: Shelter operations are stable. Maintain current practices.")
                
                st.divider()
                
                # ========== NEXT MONTH FORECAST ==========
                st.subheader("📅 Next Month Forecast Dashboard")
                
                # Prepare time series data
                if 'date' in df.columns:
                    # Convert date to datetime
                    forecast_df = df.copy()
                    forecast_df['date'] = pd.to_datetime(forecast_df['date'])
                    forecast_df = forecast_df.sort_values('date')
                    
                    # Detect if data is monthly or daily
                    date_diff = (forecast_df['date'].iloc[1] - forecast_df['date'].iloc[0]).days
                    is_monthly = date_diff >= 25  # If difference is ~30 days, it's monthly data
                    
                    # Simple linear regression forecast
                    from sklearn.linear_model import LinearRegression
                    
                    # Prepare base data
                    X_days = np.arange(len(forecast_df)).reshape(-1, 1)
                    
                    # For monthly data, predict just the next month
                    # For daily data, predict next 30 days
                    n_predictions = 1 if is_monthly else 30
                    future_days = np.arange(len(forecast_df), len(forecast_df) + n_predictions).reshape(-1, 1)
                    
                    # Dictionary to store forecasts
                    forecasts = {}
                    metrics_to_forecast = ['adoptions', 'euthanasia', 'foster_placements', 'total_intake', 'owner_surrender', 'stray_intake']
                    
                    # Generate forecasts for each metric
                    for metric in metrics_to_forecast:
                        if metric in forecast_df.columns:
                            y_values = forecast_df[metric].values
                            model = LinearRegression()
                            model.fit(X_days, y_values)
                            
                            predictions = model.predict(future_days)
                            y_pred_train = model.predict(X_days)
                            r2 = r2_score(y_values, y_pred_train)
                            trend = model.coef_[0]
                            
                            # For monthly data: next month prediction vs last month
                            # For daily data: sum of next 30 days vs last 30 days
                            if is_monthly:
                                forecast_value = predictions[0]
                                last_value = y_values[-1]
                                comparison_label = "vs last month"
                            else:
                                forecast_value = predictions.sum()
                                last_value = y_values[-30:].sum() if len(y_values) >= 30 else y_values.sum()
                                comparison_label = "vs last 30 days"
                            
                            forecasts[metric] = {
                                'predictions': predictions,
                                'r2': r2,
                                'trend': trend,
                                'model': model,
                                'historical': y_values,
                                'current_avg': y_values.mean(),
                                'forecast_avg': predictions.mean(),
                                'forecast_total': forecast_value,
                                'last_value': last_value,
                                'comparison_label': comparison_label,
                                'is_monthly': is_monthly
                            }
                    
                    # ========== KEY METRICS CARDS ==========
                    st.markdown("### 🎯 Key Performance Forecasts")
                    
                    if is_monthly:
                        st.info("📊 Data frequency: **Monthly** | Showing next month's forecast")
                    else:
                        st.info("📊 Data frequency: **Daily** | Showing 30-day forecast")
                    
                    metric_cols = st.columns(4)
                    
                    # Adoptions Forecast
                    if 'adoptions' in forecasts:
                        with metric_cols[0]:
                            f = forecasts['adoptions']
                            delta = int(f['forecast_total'] - f['last_value'])
                            period_label = "Next Month" if is_monthly else "30-Day Total"
                            st.metric(
                                f"📊 Adoptions",
                                f"{int(f['forecast_total'])}",
                                delta=f"{delta:+d} {f['comparison_label']}",
                                delta_color="normal"
                            )
                    
                    # Euthanasia Forecast
                    if 'euthanasia' in forecasts:
                        with metric_cols[1]:
                            f = forecasts['euthanasia']
                            delta = int(f['forecast_total'] - f['last_value'])
                            st.metric(
                                f"⚠️ Euthanasia",
                                f"{int(f['forecast_total'])}",
                                delta=f"{delta:+d} {f['comparison_label']}",
                                delta_color="inverse"
                            )
                    
                    # Foster Placements Forecast
                    if 'foster_placements' in forecasts:
                        with metric_cols[2]:
                            f = forecasts['foster_placements']
                            delta = int(f['forecast_total'] - f['last_value'])
                            st.metric(
                                f"🏠 Foster Placements",
                                f"{int(f['forecast_total'])}",
                                delta=f"{delta:+d} {f['comparison_label']}"
                            )
                    
                    # Total Intake Forecast
                    if 'total_intake' in forecasts:
                        with metric_cols[3]:
                            f = forecasts['total_intake']
                            delta = int(f['forecast_total'] - f['last_value'])
                            st.metric(
                                f"📥 Total Intake",
                                f"{int(f['forecast_total'])}",
                                delta=f"{delta:+d} {f['comparison_label']}"
                            )
                    
                    st.divider()
                    
                    # ========== VISUALIZATIONS ==========
                    st.markdown("### 📈 Forecast Visualizations")
                    
                    # Create tabs for different metrics
                    tabs = st.tabs(["Adoptions", "Euthanasia", "Foster Placements", "Intake Trends"])
                    
                    # Adoptions tab
                    with tabs[0]:
                        if 'adoptions' in forecasts:
                            f = forecasts['adoptions']
                            fig, ax = plt.subplots(figsize=(12, 6))
                            
                            ax.plot(forecast_df['date'], f['historical'], 'b-o', label='Historical', alpha=0.7, linewidth=2)
                            
                            last_date = forecast_df['date'].iloc[-1]
                            future_dates = pd.date_range(start=last_date, periods=n_predictions+1, freq='MS' if is_monthly else 'D')[1:]
                            ax.plot(future_dates, f['predictions'], 'g--o', label='Forecast', alpha=0.7, linewidth=2)
                            ax.fill_between(future_dates, f['predictions'] - 15, f['predictions'] + 15, 
                                          alpha=0.2, color='green', label='Confidence Interval')
                            
                            ax.set_xlabel('Date', fontsize=12)
                            ax.set_ylabel('Number of Adoptions', fontsize=12)
                            ax.set_title(f'Adoption Forecast', fontsize=14, fontweight='bold')
                            ax.legend()
                            ax.grid(True, alpha=0.3)
                            plt.xticks(rotation=45)
                            plt.tight_layout()
                            st.pyplot(fig)
                            plt.close()
                    
                    # Euthanasia tab
                    with tabs[1]:
                        if 'euthanasia' in forecasts:
                            f = forecasts['euthanasia']
                            fig, ax = plt.subplots(figsize=(12, 6))
                            
                            ax.plot(forecast_df['date'], f['historical'], 'r-o', label='Historical', alpha=0.7, linewidth=2)
                            
                            last_date = forecast_df['date'].iloc[-1]
                            future_dates = pd.date_range(start=last_date, periods=n_predictions+1, freq='MS' if is_monthly else 'D')[1:]
                            ax.plot(future_dates, f['predictions'], 'orange', linestyle='--', marker='o', label='Forecast', alpha=0.7, linewidth=2)
                            ax.fill_between(future_dates, f['predictions'] - 3, f['predictions'] + 3, 
                                          alpha=0.2, color='red', label='Confidence Interval')
                            
                            ax.set_xlabel('Date', fontsize=12)
                            ax.set_ylabel('Number of Euthanasias', fontsize=12)
                            ax.set_title(f'Euthanasia Forecast', fontsize=14, fontweight='bold')
                            ax.legend()
                            ax.grid(True, alpha=0.3)
                            plt.xticks(rotation=45)
                            plt.tight_layout()
                            st.pyplot(fig)
                            plt.close()
                    
                    # Foster Placements tab
                    with tabs[2]:
                        if 'foster_placements' in forecasts:
                            f = forecasts['foster_placements']
                            fig, ax = plt.subplots(figsize=(12, 6))
                            
                            ax.plot(forecast_df['date'], f['historical'], 'purple', marker='o', label='Historical', alpha=0.7, linewidth=2)
                            
                            last_date = forecast_df['date'].iloc[-1]
                            future_dates = pd.date_range(start=last_date, periods=n_predictions+1, freq='MS' if is_monthly else 'D')[1:]
                            ax.plot(future_dates, f['predictions'], 'violet', linestyle='--', marker='o', label='Forecast', alpha=0.7, linewidth=2)
                            ax.fill_between(future_dates, f['predictions'] - 10, f['predictions'] + 10, 
                                          alpha=0.2, color='purple', label='Confidence Interval')
                            
                            ax.set_xlabel('Date', fontsize=12)
                            ax.set_ylabel('Number of Foster Placements', fontsize=12)
                            ax.set_title(f'Foster Placement Forecast', fontsize=14, fontweight='bold')
                            ax.legend()
                            ax.grid(True, alpha=0.3)
                            plt.xticks(rotation=45)
                            plt.tight_layout()
                            st.pyplot(fig)
                            plt.close()
                    
                    # Intake Trends tab
                    with tabs[3]:
                        if 'total_intake' in forecasts:
                            f = forecasts['total_intake']
                            fig, ax = plt.subplots(figsize=(12, 6))
                            
                            ax.plot(forecast_df['date'], f['historical'], 'teal', marker='o', label='Historical Total Intake', alpha=0.7, linewidth=2)
                            
                            # Add owner surrender and stray if available
                            if 'owner_surrender' in forecasts:
                                ax.plot(forecast_df['date'], forecasts['owner_surrender']['historical'], 
                                       'orange', marker='s', label='Owner Surrenders', alpha=0.5, linestyle='--')
                            if 'stray_intake' in forecasts:
                                ax.plot(forecast_df['date'], forecasts['stray_intake']['historical'], 
                                       'brown', marker='^', label='Stray Intake', alpha=0.5, linestyle='--')
                            
                            last_date = forecast_df['date'].iloc[-1]
                            future_dates = pd.date_range(start=last_date, periods=n_predictions+1, freq='MS' if is_monthly else 'D')[1:]
                            ax.plot(future_dates, f['predictions'], 'darkgreen', linestyle='--', marker='o', label='Forecast', alpha=0.7, linewidth=2)
                            
                            ax.set_xlabel('Date', fontsize=12)
                            ax.set_ylabel('Number of Animals', fontsize=12)
                            ax.set_title('Intake Trends & Forecast', fontsize=14, fontweight='bold')
                            ax.legend()
                            ax.grid(True, alpha=0.3)
                            plt.xticks(rotation=45)
                            plt.tight_layout()
                            st.pyplot(fig)
                            plt.close()
                    
                    st.divider()
                    
                    # ========== RECOMMENDED ACTIONS ==========
                    st.markdown("### 💡 Recommended Actions for Shelter Directors")
                    
                    recommendations = []
                    priority_level = "🟢 LOW"
                    
                    # Analyze trends and generate recommendations
                    
                    # 1. Adoption recommendations
                    if 'adoptions' in forecasts:
                        f = forecasts['adoptions']
                        if f['trend'] < -1:
                            recommendations.append({
                                'priority': '🔴 HIGH',
                                'category': 'Adoptions',
                                'issue': f"Adoptions declining by {abs(f['trend']):.1f} per month",
                                'actions': [
                                    "**Immediate**: Schedule adoption event within 2 weeks",
                                    "Increase social media posts to 3x daily",
                                    "Offer 50% adoption fee discount for animals over 6 months",
                                    "Partner with local pet stores for adoption days",
                                    "Create featured 'Pet of the Week' campaign"
                                ]
                            })
                            priority_level = "🔴 HIGH"
                        elif f['forecast_avg'] < f['current_avg'] * 0.9:
                            recommendations.append({
                                'priority': '🟡 MEDIUM',
                                'category': 'Adoptions',
                                'issue': f"Forecast shows {((1 - f['forecast_avg']/f['current_avg']) * 100):.0f}% decrease",
                                'actions': [
                                    "Schedule adoption event in next month",
                                    "Increase marketing budget by 20%",
                                    "Review and update animal profiles with better photos",
                                    "Contact previous adopters for testimonials"
                                ]
                            })
                            if priority_level == "🟢 LOW":
                                priority_level = "🟡 MEDIUM"
                    
                    # 2. Euthanasia recommendations
                    if 'euthanasia' in forecasts:
                        f = forecasts['euthanasia']
                        if f['trend'] > 0.5 or f['forecast_avg'] > 5:
                            recommendations.append({
                                'priority': '🔴 HIGH',
                                'category': 'Euthanasia',
                                'issue': f"Predicted {int(f['forecast_total'])} euthanasias next month",
                                'actions': [
                                    "**URGENT**: Expand foster program immediately",
                                    "Contact rescue organizations for transfers",
                                    "Implement behavior modification programs",
                                    "Increase veterinary care budget",
                                    "Consider temporary housing expansion"
                                ]
                            })
                            priority_level = "🔴 HIGH"
                    
                    # 3. Foster program recommendations
                    if 'foster_placements' in forecasts and 'total_intake' in forecasts:
                        f_foster = forecasts['foster_placements']
                        f_intake = forecasts['total_intake']
                        foster_ratio = f_foster['forecast_avg'] / f_intake['forecast_avg']
                        
                        if foster_ratio < 0.25:
                            recommendations.append({
                                'priority': '🟡 MEDIUM',
                                'category': 'Foster Program',
                                'issue': f"Only {foster_ratio*100:.0f}% of intake going to foster",
                                'actions': [
                                    "Launch foster recruitment campaign",
                                    "Offer foster training workshops",
                                    "Provide foster support kits (food, supplies)",
                                    "Create 'trial foster' program for hesitant volunteers",
                                    "Highlight foster success stories on social media"
                                ]
                            })
                    
                    # 4. Capacity management
                    if 'total_intake' in forecasts and 'adoptions' in forecasts:
                        f_intake = forecasts['total_intake']
                        f_adoptions = forecasts['adoptions']
                        net_change = f_intake['forecast_total'] - f_adoptions['forecast_total']
                        
                        if net_change > 100:
                            recommendations.append({
                                'priority': '🔴 HIGH',
                                'category': 'Capacity Management',
                                'issue': f"Net increase of {int(net_change)} animals predicted",
                                'actions': [
                                    "**CRITICAL**: Implement intake reduction strategies",
                                    "Expand adoption AND foster programs simultaneously",
                                    "Contact neighboring shelters for transfers",
                                    "Increase spay/neuter outreach to reduce strays",
                                    "Consider temporary overflow facility"
                                ]
                            })
                            priority_level = "🔴 HIGH"
                        elif net_change > 50:
                            recommendations.append({
                                'priority': '🟡 MEDIUM',
                                'category': 'Capacity Management',
                                'issue': f"Moderate growth of {int(net_change)} animals predicted",
                                'actions': [
                                    "Increase adoption event frequency",
                                    "Recruit 5-10 new foster families",
                                    "Review intake policies",
                                    "Prepare overflow contingency plan"
                                ]
                            })
                    
                    # 5. Positive trends
                    if 'adoptions' in forecasts:
                        f = forecasts['adoptions']
                        if f['trend'] > 2 and not recommendations:
                            recommendations.append({
                                'priority': '🟢 LOW',
                                'category': 'Continue Current Practices',
                                'issue': "Strong positive trends across metrics",
                                'actions': [
                                    "✅ Current strategies are working well!",
                                    "Document successful practices for future reference",
                                    "Maintain current marketing efforts",
                                    "Consider scaling successful programs",
                                    "Share best practices with other shelters"
                                ]
                            })
                    
                    # Display overall priority
                    if priority_level == "🔴 HIGH":
                        st.error(f"**{priority_level} PRIORITY**: Immediate action required!")
                    elif priority_level == "🟡 MEDIUM":
                        st.warning(f"**{priority_level} PRIORITY**: Action needed within 2 weeks")
                    else:
                        st.success(f"**{priority_level} PRIORITY**: Operations stable, maintain momentum")
                    
                    # Display recommendations
                    for i, rec in enumerate(recommendations, 1):
                        with st.expander(f"{rec['priority']} | {rec['category']}: {rec['issue']}"):
                            st.markdown("**Recommended Actions:**")
                            for action in rec['actions']:
                                st.markdown(f"- {action}")
                    
                    if not recommendations:
                        st.info("No specific recommendations at this time. Continue monitoring trends.")
                
                else:
                    st.info("📊 Next month forecast requires 'date' column in your data.")
                    
                    # Show simple statistics instead
                    if 'adoptions' in df.columns:
                        st.subheader("📊 Adoption Statistics")
                        
                        avg_adoptions = df['adoptions'].mean()
                        total_adoptions = df['adoptions'].sum()
                        
                        stat_col1, stat_col2 = st.columns(2)
                        with stat_col1:
                            st.metric("Average Adoptions", f"{avg_adoptions:.1f} per period")
                        with stat_col2:
                            st.metric("Total Adoptions", f"{total_adoptions}")
                
                st.success("✅ Dashboard generated successfully!")
                
            except Exception as e:
                st.error(f"❌ Error generating dashboard: {str(e)}")
                st.info("Make sure your data includes relevant columns like 'adoptions', 'capacity_utilization', etc.")

st.divider()

# ==================== SECTION 2: AI-POWERED INSIGHTS (NEW!) ====================
st.header("🤖 AI-Powered Insights & Recommendations")
st.markdown("**Leveraging OpenAI GPT to provide intelligent analysis and actionable recommendations**")

if not OPENAI_AVAILABLE:
    st.error("❌ OpenAI library not installed. Run: `pip install openai`")
elif 'openai_api_key' not in st.session_state or not st.session_state.openai_api_key:
    st.warning("⚠️ Please enter your OpenAI API key in the sidebar to use AI-powered insights.")
    st.info("""
    **Why AI Insights?**
    - Get natural language explanations of your data
    - Receive actionable recommendations for shelter operations
    - Ask questions about your analysis results
    - Understand complex patterns in simple terms
    """)
elif st.session_state.adoption_data is None:
    st.warning("⚠️ Please upload adoption data to generate AI insights.")
else:
    df = st.session_state.adoption_data.copy()
    
    # Initialize OpenAI client
    try:
        client = OpenAI(api_key=st.session_state.openai_api_key)
        
        tab1, tab2, tab3 = st.tabs(["📊 Auto-Generate Insights", "💬 Ask Questions", "📋 Generate Report"])
        
        with tab1:
            st.subheader("Automatic Data Insights")
            st.markdown("Let AI analyze your shelter data and provide actionable insights.")
            
            if st.button("🚀 Generate AI Insights", type="primary", key='generate_insights'):
                with st.spinner("🤖 AI is analyzing your data..."):
                    try:
                        # Prepare data summary for GPT
                        data_summary = f"""
                        Dataset Overview:
                        - Total Records: {len(df)}
                        - Columns: {', '.join(df.columns.tolist())}
                        - Numeric Summary:
                        {df.describe().to_string()}
                        
                        Missing Values:
                        {df.isnull().sum().to_dict()}
                        
                        Sample Data:
                        {df.head(10).to_string()}
                        """
                        
                        # Call OpenAI API
                        response = client.chat.completions.create(
                            model="gpt-4o-mini",
                            messages=[
                                {"role": "system", "content": "You are an expert data analyst specializing in animal shelter operations and analytics. Provide clear, actionable insights from data."},
                                {"role": "user", "content": f"Analyze this animal shelter dataset and provide 5 key insights and 3 actionable recommendations:\n\n{data_summary}"}
                            ],
                            temperature=0.7,
                            max_tokens=1000
                        )
                        
                        insights = response.choices[0].message.content
                        st.session_state.analysis_results['ai_insights'] = insights
                        
                        st.success("✅ AI Analysis Complete!")
                        st.markdown("### 🎯 Key Insights & Recommendations")
                        st.markdown(insights)
                        
                    except Exception as e:
                        st.error(f"❌ Error generating insights: {str(e)}")
                        st.info("Please check your API key and internet connection.")
        
        with tab2:
            st.subheader("Ask Questions About Your Data")
            st.markdown("Chat with AI to understand your shelter data better.")
            
            # Display chat history
            for i, (question, answer) in enumerate(st.session_state.chat_history):
                st.markdown(f"**You:** {question}")
                st.markdown(f"**AI:** {answer}")
                st.divider()
            
            # Question input
            user_question = st.text_input("Ask a question about your shelter data:", key='user_question')
            
            if st.button("💬 Ask AI", type="primary", key='ask_question'):
                if user_question:
                    with st.spinner("🤖 AI is thinking..."):
                        try:
                            # Prepare context
                            data_context = f"""
                            Dataset Information:
                            - Records: {len(df)}
                            - Columns: {', '.join(df.columns.tolist())}
                            - Summary Statistics:
                            {df.describe().to_string()}
                            """
                            
                            # Call OpenAI API
                            response = client.chat.completions.create(
                                model="gpt-4o-mini",
                                messages=[
                                    {"role": "system", "content": "You are an expert data analyst for animal shelters. Answer questions clearly and provide actionable insights based on the data provided."},
                                    {"role": "user", "content": f"Data Context:\n{data_context}\n\nQuestion: {user_question}"}
                                ],
                                temperature=0.7,
                                max_tokens=500
                            )
                            
                            answer = response.choices[0].message.content
                            st.session_state.chat_history.append((user_question, answer))
                            
                            st.markdown(f"**You:** {user_question}")
                            st.markdown(f"**AI:** {answer}")
                            
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
                else:
                    st.warning("Please enter a question.")
            
            if st.button("🗑️ Clear Chat History", key='clear_chat'):
                st.session_state.chat_history = []
                st.rerun()
        
        with tab3:
            st.subheader("Generate Executive Summary Report")
            st.markdown("Create a comprehensive business report based on your analysis.")
            
            report_type = st.selectbox(
                "Select Report Type",
                ["Executive Summary", "Operational Insights", "Trend Analysis", "Resource Allocation"],
                key='report_type'
            )
            
            if st.button("📄 Generate Report", type="primary", key='generate_report'):
                with st.spinner("🤖 Generating professional report..."):
                    try:
                        # Gather all analysis results
                        analysis_summary = f"""
                        Dataset: {len(df)} records with {len(df.columns)} features
                        
                        Key Statistics:
                        {df.describe().to_string()}
                        
                        Previous Analysis Results:
                        {st.session_state.analysis_results}
                        """
                        
                        # Call OpenAI API
                        response = client.chat.completions.create(
                            model="gpt-4o-mini",
                            messages=[
                                {"role": "system", "content": f"You are a business analyst creating a professional {report_type} for animal shelter management. Write in a clear, executive-friendly style."},
                                {"role": "user", "content": f"Create a comprehensive {report_type} report based on this data:\n\n{analysis_summary}"}
                            ],
                            temperature=0.7,
                            max_tokens=1500
                        )
                        
                        report = response.choices[0].message.content
                        
                        st.success("✅ Report Generated!")
                        st.markdown("### 📊 Business Report")
                        st.markdown(report)
                        
                        # Download button
                        st.download_button(
                            label="⬇️ Download Report",
                            data=report,
                            file_name=f"shelter_report_{report_type.lower().replace(' ', '_')}.txt",
                            mime="text/plain"
                        )
                        
                    except Exception as e:
                        st.error(f"❌ Error generating report: {str(e)}")
        
    except Exception as e:
        st.error(f"❌ Error initializing OpenAI: {str(e)}")
        st.info("Please check your API key is valid.")

st.divider()

# Footer
st.divider()
st.markdown("---")
st.markdown("**© 2025 Shelter Forecast Analytics** | Predictive Analytics for Animal Welfare")
