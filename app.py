import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import requests
from streamlit_lottie import st_lottie

# --- 1. Page Configuration ---
st.set_page_config(page_title="Outlier Detection Pro", page_icon="✨", layout="wide")

# --- Custom CSS for Styling ---
st.markdown("""
    <style>
    /* Footer Styling */
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #0E1117;
        color: #FAFAFA;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        border-top: 2px solid #00B4D8;
        z-index: 100;
    }
    
    /* Header Text Styling */
    .header-title {
        font-family: 'Helvetica', sans-serif;
        font-size: 40px;
        font-weight: 700;
        color: #00B4D8;
        margin-bottom: 0;
    }
    .header-subtitle {
        font-family: 'Helvetica', sans-serif;
        font-size: 20px;
        color: #FAFAFA;
        margin-top: -10px;
    }

    /* Hide Streamlit Default Footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- FUNCTION TO LOAD LOTTIE ANIMATIONS ---
def load_lottieurl(url):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None

# --- Load Assets (Animations) ---
lottie_header_tech = load_lottieurl("https://assets6.lottiefiles.com/packages/lf20_w51pcehl.json") # Tech Brain
lottie_home = load_lottieurl("https://assets10.lottiefiles.com/packages/lf20_qp1q7mct.json")
lottie_analysis = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_sgx509.json")
lottie_clean = load_lottieurl("https://assets9.lottiefiles.com/packages/lf20_j1adxtyb.json")

# ==========================================
# CUSTOM HEADER SECTION (Text + Animation)
# ==========================================
header_col1, header_col2 = st.columns([4, 1])

with header_col1:
    # फोटो की जगह अब सुंदर टेक्स्ट आएगा
    st.markdown('<p class="header-title">PRAKASH BOKARVADIYA</p>', unsafe_allow_html=True)
    st.markdown('<p class="header-subtitle">DATA SCIENTIST & ANALYST</p>', unsafe_allow_html=True)

with header_col2:
    
    if lottie_header_tech:
        st_lottie(lottie_header_tech, height=80, key="header_anim")

st.markdown("---") # लाइन

# --- 2. Session State ---
if 'df' not in st.session_state:
    st.session_state['df'] = None
if 'original_df' not in st.session_state:
    st.session_state['original_df'] = None

# --- 3. Sidebar Navigation ---
st.sidebar.title("🔍 Menu")
page = st.sidebar.radio("Go to", ["🏠 Home & Upload", "📈 Analysis (Graphs)", "🛠️ Clean Data"])

# ==========================================
# PAGE 1: HOME & UPLOAD
# ==========================================
if page == "🏠 Home & Upload":
    
    col_text, col_anim = st.columns([2, 1])
    
    with col_text:
        st.title("📊 Intelligent Outlier Manager")
        st.markdown("### Welcome! 👋")
        st.write("Upload your CSV file to automatically detect, visualize, and fix outliers in your data.")
        st.write("---")
        
        uploaded_file = st.file_uploader("📂 Upload CSV File Here", type=["csv"])
    
    with col_anim:
        if lottie_home:
            st_lottie(lottie_home, height=250, key="home_anim")

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.session_state['df'] = df
            st.session_state['original_df'] = df.copy()
            
            st.success("✅ File Uploaded Successfully!")
            
            c1, c2, c3 = st.columns(3)
            c1.metric("Total Rows", df.shape[0])
            c2.metric("Total Columns", df.shape[1])
            c3.metric("Duplicates", df.duplicated().sum())
            
            st.write("#### Preview (Top 5 Rows):")
            st.dataframe(df.head())
            
        except Exception as e:
            st.error(f"❌ Error reading file: {e}")
            
    elif st.session_state['df'] is not None:
        st.info("File is loaded. Go to the next tabs to analyze.")
        st.dataframe(st.session_state['df'].head())

# ==========================================
# PAGE 2: ANALYSIS & VISUALIZATION
# ==========================================
elif page == "📈 Analysis (Graphs)":
    
    c1, c2 = st.columns([3, 1])
    with c1:
        st.title("📈 Outlier Analysis")
    with c2:
        if lottie_analysis:
            st_lottie(lottie_analysis, height=100, key="analysis_anim")
    
    if st.session_state['df'] is None:
        st.warning("⚠️ Please upload a file on the Home page first.")
    else:
        df = st.session_state['df']
        num_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if not num_cols:
            st.error("No numerical columns found.")
        else:
            tab1, tab2 = st.tabs(["📊 Graphical View", "📋 Statistical Table"])
            
            with tab1:
                col_to_plot = st.selectbox("Select Column to Analyze:", num_cols)
                graph_type = st.radio("Select Graph Type:", ["Box Plot (Recommended)", "Scatter Plot", "Histogram"], horizontal=True)
                
                fig, ax = plt.subplots(figsize=(10, 5))
                
                if "Box Plot" in graph_type:
                    sns.boxplot(x=df[col_to_plot], ax=ax, color="#FF9999")
                    ax.set_title(f"Box Plot: {col_to_plot}")
                elif "Scatter Plot" in graph_type:
                    ax.scatter(range(len(df[col_to_plot])), df[col_to_plot], color="#66b3ff", alpha=0.7)
                    ax.set_title(f"Scatter Plot: {col_to_plot}")
                elif "Histogram" in graph_type:
                    sns.histplot(df[col_to_plot], kde=True, ax=ax, color="#99ff99")
                    ax.set_title(f"Distribution: {col_to_plot}")
                
                st.pyplot(fig)
            
            with tab2:
                results = []
                for col in num_cols:
                    col_data = df[col].dropna()
                    if len(col_data) == 0: continue
                    Q1 = col_data.quantile(0.25)
                    Q3 = col_data.quantile(0.75)
                    IQR = Q3 - Q1
                    outliers = col_data[(col_data < (Q1 - 1.5 * IQR)) | (col_data > (Q3 + 1.5 * IQR))]
                    per = (len(outliers) / len(col_data)) * 100
                    suggestion = "✅ Safe" if per <= 1.5 else "🔴 Replace"
                    if per > 0 and per <= 1.5: suggestion = "⚠️ Remove"
                    results.append([col, len(outliers), f"{per:.2f}%", suggestion])
                
                st.table(pd.DataFrame(results, columns=["Column", "Outlier Count", "Percentage", "Suggestion"]))

# ==========================================
# PAGE 3: DATA CLEANING
# ==========================================
elif page == "🛠️ Clean Data":
    
    c1, c2 = st.columns([3, 1])
    with c1:
        st.title("🛠️ Remove or Replace")
    with c2:
        if lottie_clean:
            st_lottie(lottie_clean, height=120, key="clean_anim")

    if st.session_state['df'] is None:
        st.warning("⚠️ Please upload a file first.")
    else:
        df = st.session_state['df']
        num_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        c1, c2 = st.columns([1, 2])
        
        with c1:
            st.markdown("### ⚙️ Settings")
            action = st.radio("Choose Action:", ["Remove Rows", "Replace Values"])
            
            replace_strat = "Median"
            if action == "Replace Values":
                replace_strat = st.selectbox("Replace with:", ["Median (Recommended)", "Mean"])
            
            method = st.selectbox("Detection Method:", ["IQR Method", "Z-Score Method"])
            selected_cols = st.multiselect("Select Columns:", num_cols, default=num_cols)
            
        with c2:
            st.markdown("### 🚀 Execution")
            if st.button("Apply Changes Now", type="primary"):
                if not selected_cols:
                    st.error("❌ Please select at least one column.")
                else:
                    new_df = df.copy()
                    total_affected = 0
                    for col in selected_cols:
                        col_data = new_df[col]
                        if method == "IQR Method":
                            Q1 = col_data.quantile(0.25)
                            Q3 = col_data.quantile(0.75)
                            IQR = Q3 - Q1
                            lower = Q1 - 1.5 * IQR
                            upper = Q3 + 1.5 * IQR
                            is_outlier = (col_data < lower) | (col_data > upper)
                        else:
                            med = col_data.median()
                            mad = (abs(col_data - med)).median()
                            if mad == 0: continue
                            modified_z = 0.6745 * (col_data - med) / mad
                            is_outlier = abs(modified_z) > 3.5
                        
                        count = is_outlier.sum()
                        if count > 0:
                            if action == "Remove Rows":
                                new_df = new_df[~is_outlier]
                                total_affected += count
                            elif action == "Replace Values":
                                val = col_data.median() if "Median" in replace_strat else col_data.mean()
                                new_df.loc[is_outlier, col] = val
                                total_affected += count
                    
                    st.session_state['df'] = new_df
                    st.success(f"✅ Success! Processed {total_affected} data points.")
                    st.balloons()

        st.divider()
        csv = st.session_state['df'].to_csv(index=False).encode('utf-8')
        st.download_button("Download Cleaned CSV", data=csv, file_name="cleaned_data.csv", mime="text/csv")
        
        if st.button("Reset to Original"):
            st.session_state['df'] = st.session_state['original_df'].copy()
            st.rerun()

# ==========================================
# FOOTER SECTION
# ==========================================
st.markdown("""
<div class="footer">
    <p>Developed with ❤️ by <b>Prakash Bokarvadiya</b> | Data Scientist               © 2025 All Rights Reserved</p>
</div>
""", unsafe_allow_html=True)