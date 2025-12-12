import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Health Risk Factors Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling with medical-themed background
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8eef5 50%, #f0f4f8 100%);
        background-attachment: fixed;
    }
    .main::before {
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        opacity: 0.02;
        background-image: 
            repeating-linear-gradient(0deg, transparent, transparent 50px, #2c7a7b 50px, #2c7a7b 51px),
            repeating-linear-gradient(90deg, transparent, transparent 50px, #2c7a7b 50px, #2c7a7b 51px);
        pointer-events: none;
        z-index: 0;
    }
    .block-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.7);
        padding: 10px;
        border-radius: 15px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    }
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(135deg, #e6f7f7 0%, #d1f0ee 100%);
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 600;
        border: 2px solid transparent;
        transition: all 0.3s ease;
        color: #2c7a7b;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background: linear-gradient(135deg, #b2dfdb 0%, #80cbc4 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(44, 122, 123, 0.2);
        color: #1a5557;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #2c7a7b 0%, #1a5557 100%);
        color: white !important;
        border: 2px solid #14494a;
        box-shadow: 0 4px 12px rgba(44, 122, 123, 0.4);
    }
    h1 {
        color: #2c7a7b;
        font-weight: 700;
        padding-bottom: 20px;
        border-bottom: 4px solid #38a89d;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.05);
    }
    h2 {
        color: #1a5557;
        font-weight: 600;
        margin-top: 30px;
        padding: 10px 0;
        border-left: 5px solid #38a89d;
        padding-left: 15px;
    }
    h3 {
        color: #2c7a7b;
        font-weight: 500;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f0f9f9 50%, #e6f7f7 100%);
        border-right: 2px solid #b2dfdb;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stMarkdown {
        color: #1a5557 !important;
    }
    [data-testid="stSidebar"] hr {
        border-color: #80cbc4 !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: 700;
        color: #2c7a7b;
    }
    [data-testid="stMetricLabel"] {
        color: #1a5557 !important;
        font-weight: 600;
    }
    .stAlert {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        border-left: 5px solid;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    div[data-baseweb="notification"] {
        background-color: rgba(255, 255, 255, 0.95) !important;
    }
    div[data-baseweb="notification"] p {
        color: #1a5557 !important;
        font-weight: 500;
    }
    .stButton button {
        background: linear-gradient(135deg, #38a89d 0%, #2c7a7b 100%);
        color: white;
        border-radius: 10px;
        border: none;
        padding: 10px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(44, 122, 123, 0.3);
    }
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(44, 122, 123, 0.4);
        background: linear-gradient(135deg, #2c7a7b 0%, #1a5557 100%);
    }
    .stSelectbox > div > div {
        background: white;
        border-radius: 10px;
        border: 2px solid #38a89d;
        color: #1a5557;
    }
    .stSelectbox label {
        color: #1a5557 !important;
        font-weight: 600;
    }
    .stMarkdown p, .stMarkdown li {
        color: #2d3748;
    }
    div[data-baseweb="popover"] {
        background-color: white !important;
    }
    div[role="option"] {
        color: #2c7a7b !important;
        background-color: white !important;
    }
    div[role="option"]:hover {
        background-color: #e6f7f7 !important;
    }
    div[data-baseweb="select"] > div {
        background-color: white !important;
        color: #2c7a7b !important;
    }
    </style>
""", unsafe_allow_html=True)

# COLORBLIND-FRIENDLY COLOR PALETTE (IBM Color Blind Safe)
HEALTH_COLORS = {
    'primary': '#006BA4',
    'secondary': '#FF800E',
    'warning': '#FFBC79',
    'danger': '#C85200',
    'info': '#595959',
    'success': '#5F9ED1',
    'diseases': {
        'Hypertension': '#C85200',
        'Diabetes': '#FF800E',
        'Obesity': '#FFBC79',
        'Asthma': '#006BA4',
        'Arthritis': '#595959',
        'Cancer': '#A2C8EC',
        'Healthy': '#00A08A'
    }
}

@st.cache_data
def load_data():
    df = pd.read_csv('Cleaned_Dataset.csv')
    df.columns = df.columns.str.strip()
    return df

NORMAL_RANGES = {
    'Glucose': (70, 100),
    'Blood Pressure': (90, 120),
    'BMI': (18.5, 24.9),
    'Oxygen Saturation': (95, 100),
    'Cholesterol': (125, 200),
    'Triglycerides': (0, 150),
    'HbA1c': (4.0, 5.6)
}

DISEASE_FACTORS = {
    'Hypertension': {
        'Blood Pressure': 'high', 'BMI': 'high', 'Cholesterol': 'high',
        'Glucose': 'both', 'Oxygen Saturation': 'both', 'Triglycerides': 'both', 'HbA1c': 'both'
    },
    'Diabetes': {
        'Glucose': 'high', 'HbA1c': 'high', 'BMI': 'high', 'Cholesterol': 'both',
        'Blood Pressure': 'both', 'Oxygen Saturation': 'both', 'Triglycerides': 'both'
    },
    'Obesity': {
        'BMI': 'high', 'Cholesterol': 'high', 'Triglycerides': 'high',
        'Glucose': 'both', 'Blood Pressure': 'both', 'Oxygen Saturation': 'both', 'HbA1c': 'both'
    },
    'Asthma': {
        'Oxygen Saturation': 'both', 'BMI': 'both', 'Glucose': 'both',
        'Blood Pressure': 'both', 'Cholesterol': 'both', 'Triglycerides': 'both', 'HbA1c': 'both'
    },
    'Arthritis': {
        'BMI': 'both', 'Cholesterol': 'both', 'Glucose': 'both',
        'Blood Pressure': 'high', 'Oxygen Saturation': 'both', 'Triglycerides': 'both', 'HbA1c': 'both'
    },
    'Cancer': {
        'BMI': 'low', 'Cholesterol': 'low', 'Oxygen Saturation': 'low',
        'Glucose': 'both', 'Blood Pressure': 'both', 'Triglycerides': 'both', 'HbA1c': 'both'
    }
}

LIFESTYLE_FACTORS = {
    'Physical Activity': {'type': 'low', 'normal_range': (5, 10)},
    'Diet Score': {'type': 'low', 'normal_range': (5, 10)},
    'Stress Level': {'type': 'high', 'normal_range': (0, 5)},
    'Smoking': {'type': 'binary'},
    'Alcohol': {'type': 'binary'}
}

def disease_deviation(value, normal_range, direction):
    low, high = normal_range
    if direction == 'high':
        return max(0, (value - high) / (high - low))
    elif direction == 'low':
        return max(0, (low - value) / (high - low))
    elif direction == 'both':
        if value < low:
            return (low - value) / (high - low)
        elif value > high:
            return (value - high) / (high - low)
        else:
            return 0
    else:
        return 0

def lifestyle_deviation(value, factor_info):
    f_type = factor_info['type']
    if pd.isnull(value):
        return 0
    if f_type == 'low':
        low, high = factor_info['normal_range']
        if value < low:
            return round((low - value) / (high - low), 2)
        else:
            return 0
    elif f_type == 'high':
        low, high = factor_info['normal_range']
        if value > high:
            return round((value - high) / (high - low), 2)
        else:
            return 0
    elif f_type == 'binary':
        try:
            return float(value)
        except:
            return 0
    else:
        return 0

def main():
    st.title("Health Risk Factors Analysis Dashboard")
    st.markdown("### Comprehensive analysis of health metrics and lifestyle factors across medical conditions")
    
    try:
        df = load_data()
    except FileNotFoundError:
        st.error("Please upload 'Cleaned_Dataset.csv' to the same directory as this script.")
        st.stop()
    
    with st.sidebar:
        st.markdown("""
            <div style='text-align: center; padding: 20px 0;'>
                <p style='font-size: 30px; color: #2c7a7b; margin-top: 5px;'>Health Analytics</p>
            </div>
        """, unsafe_allow_html=True)
        st.title("Navigation")
        st.markdown("---")
        
        st.subheader("Dataset Overview")
        st.metric("Total Patients", len(df))
        st.metric("Medical Conditions", df['Medical Condition'].nunique())
        st.metric("Age Range", f"{df['Age'].min()}-{df['Age'].max()}")
        
        st.markdown("---")
        st.info("**Accessibility Features:**\n- Colorblind-friendly palette\n- High contrast colors\n- Large, clear fonts\n- Value labels on charts")
        
        st.markdown("---")
        st.markdown("---")
        st.subheader("Global Clinical Averages")
        col_g1, col_g2 = st.columns(2)
        with col_g1:
            st.metric("Avg BMI", f"{df['BMI'].mean():.1f}")
            st.metric("Avg BP", f"{df['Blood Pressure'].mean():.0f}")
            st.metric("Avg Glucose", f"{df['Glucose'].mean():.0f}")
            st.metric("Avg HbA1c", f"{df['HbA1c'].mean():.1f}")
        with col_g2:
            st.metric("Avg O2 Sat", f"{df['Oxygen Saturation'].mean():.1f}%")
            st.metric("Avg Chol", f"{df['Cholesterol'].mean():.0f}")
            st.metric("Avg Triglyc", f"{df['Triglycerides'].mean():.0f}")
            
        st.subheader("Lifestyle Averages")
        col_l1, col_l2 = st.columns(2)
        with col_l1:
            st.metric("Smokers", f"{(df['Smoking'].mean()*100):.1f}%")
        with col_l2:
            st.metric("Alcohol", f"{(df['Alcohol'].mean()*100):.1f}%")
    
    df['Age_Group'] = pd.cut(df['Age'], 
                              bins=[0, 18, 30, 40, 50, 60, 70, 100], 
                              labels=['0-18', '19-30', '31-40', '41-50', '51-60', '61-70', '70+'])
    
    health_factors = ['Glucose', 'Blood Pressure', 'BMI', 'Oxygen Saturation', 
                      'Cholesterol', 'Triglycerides', 'HbA1c']
    
    for condition in DISEASE_FACTORS.keys():
        condition_data = df[df['Medical Condition'] == condition]
        for factor in health_factors:
            direction = DISEASE_FACTORS[condition].get(factor, 'none')
            col_name = f'{condition}_{factor}_dev'
            df.loc[condition_data.index, col_name] = condition_data[factor].apply(
                lambda x: disease_deviation(x, NORMAL_RANGES[factor], direction)
            )
    
    numeric_factors = [f for f, info in LIFESTYLE_FACTORS.items() 
                       if info['type'] in ['low', 'high'] and f in df.columns]
    
    for factor in numeric_factors:
        df[factor] = pd.to_numeric(df[factor], errors='coerce')
    
    if numeric_factors:
        df = df.dropna(subset=numeric_factors)
    
    for factor, info in LIFESTYLE_FACTORS.items():
        col_name = f'{factor}_deviation'
        if factor in df.columns:
            df[col_name] = df[factor].apply(lambda x: lifestyle_deviation(x, info))
    
    # Set matplotlib defaults for accessibility
    plt.rcParams['font.size'] = 13
    plt.rcParams['axes.labelsize'] = 14
    plt.rcParams['axes.labelweight'] = 'bold'
    plt.rcParams['axes.titlesize'] = 16
    plt.rcParams['axes.titleweight'] = 'bold'
    plt.rcParams['xtick.labelsize'] = 12
    plt.rcParams['ytick.labelsize'] = 12
    plt.rcParams['legend.fontsize'] = 11
    plt.rcParams['figure.titlesize'] = 18
    plt.rcParams['figure.titleweight'] = 'bold'
    
    tabs = st.tabs([
        "Disease Distribution", 
        "Health Factors", 
        "Lifestyle Analysis",
        "Physical Activity vs Diet",
        "Family History",
        "Age-Related Trends",
        "Healthy vs Diseased",
        "Lifestyle Heatmap"
    ])
    
    # Tab 1: Disease Distribution
    with tabs[0]:
        st.header("Disease Distribution by Age Group")
        st.markdown("Understanding how different medical conditions are distributed across age groups")
        
        disease_age = pd.crosstab(df['Age_Group'], df['Medical Condition'])
        disease_age_pct = disease_age.div(disease_age.sum(axis=1), axis=0) * 100
        
        fig, ax = plt.subplots(figsize=(16, 9))
        disease_age_pct.plot(kind='bar', stacked=True, ax=ax, 
                            color=[HEALTH_COLORS['diseases'].get(col, '#595959') 
                                   for col in disease_age_pct.columns],
                            edgecolor='black', linewidth=2.5)
        ax.set_title('Disease Distribution by Age Group (%)', fontsize=20, fontweight='bold', pad=25)
        ax.set_xlabel('Age Group', fontsize=16, fontweight='bold')
        ax.set_ylabel('Percentage', fontsize=16, fontweight='bold')
        ax.legend(title='Medical Condition', bbox_to_anchor=(1.05, 1), 
                 loc='upper left', frameon=True, shadow=True, fontsize=13, title_fontsize=14)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', fontsize=14)
        ax.tick_params(axis='y', labelsize=14)
        
        for c in ax.containers:
            labels = [f'{v.get_height():.0f}%' if v.get_height() > 5 else '' for v in c]
            ax.bar_label(c, labels=labels, label_type='center', fontsize=12, 
                        color='white', weight='bold', padding=0)
            
        ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=1.5)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

        st.info("""
        **Insight:** 
        We can see that the big bar of Asthma in the 0-18 group (80%).  
        But, the disease intensity decreases as the age increases Asthma and Healthy 
        percentages decrease after age 18, while Obesity and Hypertension increases from the 
        young age to the old age groups. 
        Other factors like obesity and diabetes don't show a constant trend with age like 
        hypertension and asthma.  
        With the increasing age, we can clearly see that the number of healthy people decreases, 
        and people gets involved in diseases
        """)
        
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Most Affected Age Group", 
                     disease_age.sum(axis=1).idxmax(),
                     delta="Highest patient count")
        with col2:
            most_common = df['Medical Condition'].value_counts().index[0]
            st.metric("Most Common Condition", most_common)
        with col3:
            total_diseased = len(df[df['Medical Condition'] != 'Healthy'])
            diseased_pct = (total_diseased / len(df)) * 100
            st.metric("Total Patient %", f"{diseased_pct:.1f}%")
    
    # Tab 2: Health Factor Deviations
    with tabs[1]:
        st.header("Health Factor Deviations by Medical Condition")
        st.markdown("Heatmap showing how different health metrics deviate from normal ranges across conditions")
        
        deviation_matrix = pd.DataFrame(index=[c for c in DISEASE_FACTORS.keys()], 
                                       columns=health_factors)
        for condition in deviation_matrix.index:
            for factor in health_factors:
                deviation_matrix.loc[condition, factor] = df.loc[
                    df['Medical Condition'] == condition, 
                    f'{condition}_{factor}_dev'
                ].mean()
        
        deviation_matrix = deviation_matrix.astype(float)
        
        fig, ax = plt.subplots(figsize=(16, 10))
        sns.heatmap(deviation_matrix, annot=True, fmt='.2f', cmap='YlOrRd', 
                   cbar_kws={'label': 'Average Deviation (Higher = Worse)'}, linewidths=3,
                   ax=ax, annot_kws={'size': 13, 'weight': 'bold'})
        ax.set_title('Health Factor Deviations by Medical Condition', 
                    fontsize=20, fontweight='bold', pad=25)
        ax.set_xlabel('Health Factors', fontsize=16, fontweight='bold')
        ax.set_ylabel('Medical Conditions', fontsize=16, fontweight='bold')
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', fontsize=14)
        ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=14)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
        
        st.info("**Interpretation:** Higher values (darker colors) indicate greater deviation from normal ranges. Lighter colors indicate closer to normal.")
    
    # Tab 3: Lifestyle Factor Deviations
    with tabs[2]:
        st.header("Lifestyle Factor Deviations by Medical Condition")
        st.markdown("Analysis of lifestyle choices and their correlation with health conditions")
        
        lifestyle_factors = list(LIFESTYLE_FACTORS.keys())
        conditions = df['Medical Condition'].unique()
        
        deviation_matrix = pd.DataFrame(index=[c for c in conditions if c != 'Healthy'], 
                                       columns=lifestyle_factors)
        for condition in deviation_matrix.index:
            for factor in lifestyle_factors:
                col_name = f'{factor}_deviation'
                deviation_matrix.loc[condition, factor] = df.loc[
                    df['Medical Condition'] == condition, col_name
                ].mean()
        
        deviation_matrix = deviation_matrix.astype(float)
        
        fig, ax = plt.subplots(figsize=(16, 10))
        sns.heatmap(deviation_matrix, annot=True, fmt='.2f', cmap='YlOrRd', 
                   cbar_kws={'label': 'Average Deviation (Higher = Worse)'}, linewidths=3,
                   ax=ax, annot_kws={'size': 13, 'weight': 'bold'})
        ax.set_title('Lifestyle Factor Deviations by Medical Condition', 
                    fontsize=20, fontweight='bold', pad=25)
        ax.set_xlabel('Lifestyle Factors', fontsize=16, fontweight='bold')
        ax.set_ylabel('Medical Conditions', fontsize=16, fontweight='bold')
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', fontsize=14)
        ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=14)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
        
        st.warning("**Key Insight:** Poor lifestyle choices (higher deviations) are strongly associated with chronic diseases.")
    
    # Tab 4: Physical Activity vs Diet
    with tabs[3]:
        st.header("Physical Activity vs Diet Quality Analysis")
        st.markdown("Interactive scatter plot comparing physical activity and diet scores")
        
        all_conditions = ['All Diseases'] + sorted(df['Medical Condition'].unique().tolist())
        selected_condition = st.selectbox(
            "Select Medical Condition to View:",
            all_conditions,
            key="scatter_selector"
        )
        
        fig, ax = plt.subplots(figsize=(16, 10))
        
        if selected_condition == 'All Diseases':
            for condition in df['Medical Condition'].unique():
                condition_data = df[df['Medical Condition'] == condition]
                color = HEALTH_COLORS['diseases'].get(condition, '#595959')
                ax.scatter(condition_data['Physical Activity'], 
                          condition_data['Diet Score'],
                          label=condition, alpha=0.7, s=120, 
                          color=color, edgecolors='black', linewidth=1.5)
        else:
            condition_data = df[df['Medical Condition'] == selected_condition]
            color = HEALTH_COLORS['diseases'].get(selected_condition, '#006BA4')
            ax.scatter(condition_data['Physical Activity'], 
                      condition_data['Diet Score'],
                      label=selected_condition, alpha=0.7, s=150, 
                      color=color, edgecolors='black', linewidth=2)
        
        ax.set_xlabel('Physical Activity Score', fontsize=16, fontweight='bold')
        ax.set_ylabel('Diet Score', fontsize=16, fontweight='bold')
        ax.set_title(f'Physical Activity vs Diet Quality - {selected_condition}', 
                    fontsize=20, fontweight='bold', pad=25)
        ax.legend(loc='best', fontsize=13, frameon=True, shadow=True)
        ax.grid(True, alpha=0.4, linestyle='--', linewidth=1.5)
        ax.axvline(x=5, color='#000000', linestyle='--', alpha=0.6, linewidth=3)
        ax.axhline(y=5, color='#000000', linestyle='--', alpha=0.6, linewidth=3)
        ax.tick_params(axis='both', labelsize=14)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
        
        st.success("""
        **Insight:** 
        This scatter plot reveals the correlation between Physical Activity and Diet Quality. 
        - **Top Right corner:** people with both high physical activity and good diet (Ideal).
        - **Bottom Left corner:** people with low physical activity and poor diet (High Risk).
        For most diseases, you may observe a group in the lower-left, indicating poor lifestyle factors are correlated with these conditions.
        """)

        if selected_condition != 'All Diseases':
            cond_data = df[df['Medical Condition'] == selected_condition]
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Avg Physical Activity", f"{cond_data['Physical Activity'].mean():.2f}")
                st.metric("Avg Diet Score", f"{cond_data['Diet Score'].mean():.2f}")
            with col2:
                pa_good = (cond_data['Physical Activity'] >= 5).sum() / len(cond_data) * 100
                diet_good = (cond_data['Diet Score'] >= 5).sum() / len(cond_data) * 100
                st.metric("Good PA %", f"{pa_good:.1f}%")
                st.metric("Good Diet %", f"{diet_good:.1f}%")
        
        # Correlation Analysis
        if selected_condition != 'All Diseases':
            corr = cond_data['Physical Activity'].corr(cond_data['Diet Score'])
            st.metric("Correlation (Activity vs Diet)", f"{corr:.3f}", 
                     delta="Strong Positive Correlation" if corr > 0.5 else "Moderate/Weak Correlation")
    
    # Tab 5: Family History
    with tabs[4]:
        st.header("Relative Risk with Family History")
        st.markdown("Impact of family history on disease risk")
        
        conditions = [c for c in df['Medical Condition'].unique() if c != 'Healthy']
        total_no_fh = len(df[df['Family History'] == 0])
        total_fh = len(df[df['Family History'] == 1])
        
        relative_risks = []
        condition_labels = []
        
        for condition in conditions:
            no_fh_count = len(df[(df['Medical Condition'] == condition) & 
                                (df['Family History'] == 0)])
            fh_count = len(df[(df['Medical Condition'] == condition) & 
                             (df['Family History'] == 1)])
            
            rate_no_fh = no_fh_count / total_no_fh if total_no_fh > 0 else 0
            rate_fh = fh_count / total_fh if total_fh > 0 else 0
            rr = rate_fh / rate_no_fh if rate_no_fh > 0 else 0
            
            relative_risks.append(rr)
            condition_labels.append(condition)
        
        colors = ['#C85200' if rr > 1 else '#00A08A' for rr in relative_risks]
        
        fig, ax = plt.subplots(figsize=(16, 10))
        bars = ax.barh(condition_labels, relative_risks, color=colors, 
                      edgecolor='black', linewidth=2.5)
        ax.axvline(x=1, color='black', linestyle='--', linewidth=3.5, 
                  label='No effect (RR=1)', zorder=3)
        ax.set_xlabel('Relative Risk', fontsize=16, fontweight='bold')
        ax.set_ylabel('Medical Condition', fontsize=16, fontweight='bold')
        ax.set_title('Relative Risk with Family History\n(RR>1: Higher risk with family history)',
                    fontsize=20, fontweight='bold', pad=25)
        ax.grid(axis='x', alpha=0.4, linestyle='--', linewidth=1.5)
        ax.legend(fontsize=14, frameon=True, shadow=True)
        ax.tick_params(axis='both', labelsize=14)
        
        for bar, rr in zip(bars, relative_risks):
            width = bar.get_width()
            ax.text(width + 0.08, bar.get_y() + bar.get_height()/2, 
                   f'{rr:.2f}', va='center', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
        
        st.info("**Note:** RR > 1 indicates increased risk with family history, which means the probability of geneticaly inherting the disease is higher. RR < 1 indicates decreased risk which means the probability of geneticaly inherting the disease is lower.")
    
    
    # Tab 6: Age-Related Trends
    with tabs[5]:
        st.header("Key Health Factors Across Age Groups")
        st.markdown("How health metrics change with age")
        
        age_groups = ['0-20', '21-30', '31-40', '41-50', '51-60', '61-70', '70+']
        df['Age_Group_Detail'] = pd.cut(df['Age'], 
                                        bins=[0, 20, 30, 40, 50, 60, 70, 100], 
                                        labels=age_groups)
        
        health_by_age = {}
        for age_group in age_groups:
            age_data = df[df['Age_Group_Detail'] == age_group]
            health_by_age[age_group] = {
                'Glucose': age_data['Glucose'].mean(),
                'Blood Pressure': age_data['Blood Pressure'].mean(),
                'BMI': age_data['BMI'].mean(),
                'Oxygen Saturation': age_data['Oxygen Saturation'].mean()
            }
        
        fig, axes = plt.subplots(2, 2, figsize=(18, 12))
        fig.suptitle('KEY HEALTH FACTORS ACROSS AGE GROUPS', fontsize=20, fontweight='bold')
        
        # Glucose
        ax = axes[0, 0]
        glucose_values = [health_by_age[ag]['Glucose'] for ag in age_groups]
        bars = ax.bar(age_groups, glucose_values, color=HEALTH_COLORS['danger'], 
                     edgecolor='black', linewidth=2, alpha=0.8)
        ax.axhspan(70, 100, alpha=0.2, color=HEALTH_COLORS['success'], label='Normal (70-100)')
        ax.axhline(y=126, color='red', linestyle='--', linewidth=2, label='Diabetes (126)')
        ax.set_xlabel('Age Group', fontsize=12, fontweight='bold')
        ax.set_ylabel('Glucose (mg/dL)', fontsize=12, fontweight='bold')
        ax.set_title('Glucose Levels', fontsize=14, fontweight='bold')
        ax.legend(fontsize=9)
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, glucose_values):
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 3,
                   f'{val:.0f}', ha='center', fontsize=10, fontweight='bold')
        
        # Blood Pressure
        ax = axes[0, 1]
        bp_values = [health_by_age[ag]['Blood Pressure'] for ag in age_groups]
        bars = ax.bar(age_groups, bp_values, color=HEALTH_COLORS['primary'], 
                     edgecolor='black', linewidth=2, alpha=0.8)
        ax.axhspan(90, 120, alpha=0.2, color=HEALTH_COLORS['success'], label='Normal (90-120)')
        ax.axhline(y=130, color='red', linestyle='--', linewidth=2, label='Hypertension (130)')
        ax.set_xlabel('Age Group', fontsize=12, fontweight='bold')
        ax.set_ylabel('BP (mmHg)', fontsize=12, fontweight='bold')
        ax.set_title('Blood Pressure', fontsize=14, fontweight='bold')
        ax.legend(fontsize=9)
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, bp_values):
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 3,
                   f'{val:.0f}', ha='center', fontsize=10, fontweight='bold')
        
        # BMI
        ax = axes[1, 0]
        bmi_values = [health_by_age[ag]['BMI'] for ag in age_groups]
        bars = ax.bar(age_groups, bmi_values, color=HEALTH_COLORS['warning'], 
                     edgecolor='black', linewidth=2, alpha=0.8)
        ax.axhspan(18.5, 24.9, alpha=0.2, color=HEALTH_COLORS['success'], 
                  label='Normal (18.5-24.9)')
        ax.axhline(y=30, color='red', linestyle='--', linewidth=2, label='Obese (30)')
        ax.set_xlabel('Age Group', fontsize=12, fontweight='bold')
        ax.set_ylabel('BMI (kg/m²)', fontsize=12, fontweight='bold')
        ax.set_title('Body Mass Index', fontsize=14, fontweight='bold')
        ax.legend(fontsize=9)
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, bmi_values):
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.8,
                   f'{val:.1f}', ha='center', fontsize=10, fontweight='bold')
        
        # Oxygen Saturation
        ax = axes[1, 1]
        o2_values = [health_by_age[ag]['Oxygen Saturation'] for ag in age_groups]
        bars = ax.bar(age_groups, o2_values, color=HEALTH_COLORS['info'], 
                     edgecolor='black', linewidth=2, alpha=0.8)
        ax.axhspan(95, 100, alpha=0.2, color=HEALTH_COLORS['success'], label='Normal (95-100)')
        ax.axhline(y=90, color='red', linestyle='--', linewidth=2, label='Hypoxemia (<90)')
        ax.set_xlabel('Age Group', fontsize=12, fontweight='bold')
        ax.set_ylabel('O2 Sat (%)', fontsize=12, fontweight='bold')
        ax.set_title('Oxygen Saturation', fontsize=14, fontweight='bold')
        ax.set_ylim(88, 102)
        ax.legend(fontsize=9)
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, o2_values):
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.4,
                   f'{val:.1f}', ha='center', fontsize=10, fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

        # Added Insight for Age-Related Trends
        st.warning("""
        **Insight:** 
        These charts track key health metrics as we age:
        - **Glucose & Blood Pressure:** They often show an upward trend with age, increasing Hypertension.
        - **BMI:** deviations might be observed in middle age.
        - **Oxygen Saturation:** May show a slight decrease in older age groups.
        By monitoring these trends, people can have a better understanding of their health and better management of age-related health risks.
        """)
    
    # Tab 7: Healthy vs Diseased (INTERACTIVE)
    with tabs[6]:
        st.header("Healthy Lifestyle Choices Make a Difference!")
        st.markdown("Compare lifestyle factors between healthy individuals and those with specific conditions")
        
        # Disease selector
        diseases = [d for d in sorted(df['Medical Condition'].unique()) if d != 'Healthy']
        selected_disease = st.selectbox(
            "Select Disease to Compare with Healthy People:",
            diseases,
            key="lifestyle_selector"
        )
        
        healthy_data = df[df['Medical Condition'] == 'Healthy']
        diseased_data = df[df['Medical Condition'] == selected_disease]
        
        lifestyle_comparison = pd.DataFrame({
            'Healthy People': [
                healthy_data['Physical Activity'].mean(),
                healthy_data['Diet Score'].mean(),
                (1 - healthy_data['Smoking'].mean()) * 10,
                (1 - healthy_data['Alcohol'].mean()) * 10
            ],
            f'{selected_disease} Patients': [
                diseased_data['Physical Activity'].mean(),
                diseased_data['Diet Score'].mean(),
                (1 - diseased_data['Smoking'].mean()) * 10,
                (1 - diseased_data['Alcohol'].mean()) * 10
            ]
        }, index=['Physical Activity', 'Diet Quality', 'Non-Smoking', 'Non-Drinking'])
        
        fig, ax = plt.subplots(figsize=(16, 9))
        x = np.arange(len(lifestyle_comparison.index))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, lifestyle_comparison['Healthy People'], width, 
                      label='Healthy People', color=HEALTH_COLORS['success'], 
                      edgecolor='black', linewidth=2)
        bars2 = ax.bar(x + width/2, lifestyle_comparison[f'{selected_disease} Patients'], width, 
                      label=f'{selected_disease} Patients', 
                      color=HEALTH_COLORS['diseases'].get(selected_disease, HEALTH_COLORS['danger']), 
                      edgecolor='black', linewidth=2)
        
        ax.set_ylabel('Score (0-10, Higher is Better)', fontsize=16, fontweight='bold')
        ax.set_title(f'HEALTHY LIFESTYLE CHOICES MAKE A DIFFERENCE!\nComparison: Healthy People vs {selected_disease} Patients',  
                    fontsize=20, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(lifestyle_comparison.index, fontsize=14, fontweight='bold')
        ax.legend(fontsize=14, frameon=True, shadow=True)
        ax.set_ylim(0, 10.5)
        ax.grid(axis='y', alpha=0.4, linestyle='--')
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.2,
                       f'{height:.1f}', ha='center', va='bottom', 
                       fontsize=12, fontweight='bold')
        
        # Add message box
        message = f"""PUBLIC HEALTH MESSAGE:
✓ Stay physically active
✓ Eat a healthy diet
✓ Don't smoke

These simple changes can prevent {selected_disease}!"""
        
        ax.text(0.02, 0.98, message, transform=ax.transAxes, 
               fontsize=13, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='#fff9c4', 
                        edgecolor='black', linewidth=2, alpha=0.9),
               fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
        
        # Show comparison metrics
        st.markdown("---")
        st.subheader(f"Detailed Comparison: Healthy vs {selected_disease}")
        
        col1, col2, col3, col4 = st.columns(4)
        
        factors = ['Physical Activity', 'Diet Score', 'Smoking', 'Alcohol']
        metrics = []
        
        for factor in factors:
            healthy_mean = healthy_data[factor].mean()
            disease_mean = diseased_data[factor].mean()
            diff = healthy_mean - disease_mean
            metrics.append((factor, healthy_mean, disease_mean, diff))
        
        with col1:
            diff_pct = (metrics[0][3] / metrics[0][2] * 100) if metrics[0][2] != 0 else 0
            st.metric("Physical Activity Gap", 
                     f"{abs(metrics[0][3]):.2f}", 
                     delta=f"{'+' if metrics[0][3]>0 else ''}{diff_pct:.0f}% vs Patients")
        
        with col2:
            diff_pct = (metrics[1][3] / metrics[1][2] * 100) if metrics[1][2] != 0 else 0
            st.metric("Diet Quality Gap", 
                     f"{abs(metrics[1][3]):.2f}",
                     delta=f"{'+' if metrics[1][3]>0 else ''}{diff_pct:.0f}% vs Patients")
        
        with col3:
            smoking_diff = (diseased_data['Smoking'].mean() - healthy_data['Smoking'].mean()) * 100
            diff_pct = (smoking_diff / (diseased_data['Smoking'].mean()*100) * 100) if diseased_data['Smoking'].mean() != 0 else 0
            st.metric("Smoking Rate Difference", 
                     f"{abs(smoking_diff):.1f}%",
                     delta=f"{'-' if smoking_diff<0 else '+'}{abs(diff_pct):.0f}% vs Patients",
                     delta_color="inverse")
        
        with col4:
            alcohol_diff = (diseased_data['Alcohol'].mean() - healthy_data['Alcohol'].mean()) * 100
            diff_pct = (alcohol_diff / (diseased_data['Alcohol'].mean()*100) * 100) if diseased_data['Alcohol'].mean() != 0 else 0
            st.metric("Drinking Rate Difference", 
                     f"{abs(alcohol_diff):.1f}%",
                     delta=f"{'-' if alcohol_diff<0 else '+'}{abs(diff_pct):.0f}% vs Patients",
                     delta_color="inverse")
    
    # Tab 8: Comprehensive Lifestyle Comparison Heatmap (NEW SEPARATE TAB)
    with tabs[7]:
        st.header("Comprehensive Lifestyle Comparison")
        st.markdown("Complete heatmap comparison of lifestyle factors across all medical conditions")
        
        healthy_data_all = df[df['Medical Condition'] == 'Healthy']
        diseases_all = [d for d in df['Medical Condition'].unique() if d != 'Healthy']
        disease_averages = {}
        
        for disease in diseases_all:
            disease_data = df[df['Medical Condition'] == disease]
            disease_averages[disease] = {
                'Physical Activity': disease_data['Physical Activity'].mean(),
                'Diet Score': disease_data['Diet Score'].mean(),
                'Stress Level': disease_data['Stress Level'].mean()
            }
        
        healthy_avg = {
            'Physical Activity': healthy_data_all['Physical Activity'].mean(),
            'Diet Score': healthy_data_all['Diet Score'].mean(),
            'Stress Level': healthy_data_all['Stress Level'].mean()
        }
        
        lifestyle_factors_heat = ['Physical Activity', 'Diet Score', 'Stress Level']
        comparison_data = []
        comparison_data.append([healthy_avg[f] for f in lifestyle_factors_heat])
        
        for disease in diseases_all:
            comparison_data.append([disease_averages[disease][f] for f in lifestyle_factors_heat])
        
        comparison_df = pd.DataFrame(comparison_data,  
                                    columns=lifestyle_factors_heat, 
                                    index=['HEALTHY'] + [d.upper() for d in diseases_all])
        
        fig, ax = plt.subplots(figsize=(12, 10))
        sns.heatmap(comparison_df, annot=True, fmt='.2f', cmap='RdYlGn',  
                   vmin=0, vmax=10, cbar_kws={'label': 'Score (0-10)'}, 
                   linewidths=3, ax=ax, annot_kws={'size': 14, 'weight': 'bold'})
        
        ax.set_title('LIFESTYLE FACTORS: COMPREHENSIVE COMPARISON\nHealthy vs All Diseases',  
                    fontsize=20, fontweight='bold', pad=20)
        ax.set_xlabel('Lifestyle Factor', fontsize=16, fontweight='bold')
        ax.set_ylabel('Medical Condition', fontsize=16, fontweight='bold')
        ax.tick_params(axis='both', labelsize=13)
        
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
        
        st.success("""
        **Key Insights:**
        - Green = Good (high activity, good diet, low stress)
        - Yellow = Moderate
        - Red = Bad (low activity, poor diet, high stress)
        
        **Pattern:** Healthy people consistently have higher physical activity, better diet quality, and lower stress levels!
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; padding: 20px; background-color: #e3f2fd; border-radius: 10px;'>
            <h3 style='color: #1565c0;'>🏥 Health Risk Factors Dashboard</h3>
            <p style='color: #424242;'>Empowering health decisions through data-driven insights</p>
            <p style='color: #757575; font-size: 12px;'>Built with Streamlit • Data Science for Healthcare</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()