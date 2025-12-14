import pandas as pd
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt

# --- Helper to calculate stats based on method ---
def get_outlier_stats(series, method='IQR'):
    series = series.dropna()
    if len(series) == 0: return 0, 0.0

    if method == 'Z-score':
        med = series.median()
        mad = (abs(series - med)).median()
        if mad == 0: return 0, 0.0
        modified_z = 0.6745 * (series - med) / mad
        outliers = series[abs(modified_z) > 3.5]
        
    elif method == 'IQR':
        Q1 = series.quantile(0.25)
        Q3 = series.quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        outliers = series[(series < lower) | (series > upper)]
        
    elif method == 'Isolation Forest':
        # Simple approximation for stats
        iso = IsolationForest(contamination=0.05, random_state=42)
        preds = iso.fit_predict(series.values.reshape(-1, 1))
        outliers = series[preds == -1]
    
    else: # Default Box Plot / IQR
        Q1 = series.quantile(0.25)
        Q3 = series.quantile(0.75)
        IQR = Q3 - Q1
        outliers = series[(series < Q1 - 1.5*IQR) | (series > Q3 + 1.5*IQR)]

    return len(outliers), (len(outliers) / len(series)) * 100

# --- Interactive Selection Function ---
def select_columns_with_suggestion(data, method='IQR'):
    new_data = data.select_dtypes(include=['number'])
    num_col = new_data.columns.tolist()
    
    print(f"\n--- Outlier Analysis ({method} Method) ---")
    print(f"{'No.':<5} {'Column Name':<20} {'Outliers (%)':<15} {'Suggestion'}")
    print("-" * 65)
    
    stats = []
    high_risk_cols = []
    
    for idx, col in enumerate(num_col, 1):
        count, per = get_outlier_stats(new_data[col], method)
        
        suggestion = "Safe to Remove"
        if per > 1.5:
            suggestion = "Better to Replace"
            high_risk_cols.append(col)
        if per == 0: 
            suggestion = "No Outliers"
        
        print(f"{idx:<5} {col:<20} {per:<15.2f}% {suggestion}")
        stats.append(col)
        
    print("-" * 65)
    user_choice = input("Enter column numbers to process (e.g., 1,3) or 'all': ")
    
    selected_columns = []
    if user_choice.lower() == 'all':
        selected_columns = stats
    else:
        try:
            indices = [int(x.strip()) for x in user_choice.split(",")]
            for i in indices:
                if 1 <= i <= len(stats):
                    selected_columns.append(stats[i-1])
        except:
            print("Invalid input.")
            return [], []

    return selected_columns, high_risk_cols

# --- Detection Methods (Keeping your existing logic) ---
def z_score_method(data):
    # Just for printing/viewing
    select_columns_with_suggestion(data, method='Z-score')

def IQR_method(data):
    select_columns_with_suggestion(data, method='IQR')

def Box_plot_Rule(data):
    select_columns_with_suggestion(data, method='IQR')

def Isolation_Forest(data):
    select_columns_with_suggestion(data, method='Isolation Forest')

# --- Visualization Methods ---
def box_plot_graphical(data):
    new_data = data.select_dtypes(include=['number'])
    num_col = new_data.columns.tolist()
    # Simple selector for graph
    for i, col in enumerate(num_col, 1): print(f"{i}. {col}")
    try:
        idx = int(input("Select column number to plot: ")) - 1
        col_name = num_col[idx]
        plt.figure(figsize=(7, 4))
        plt.boxplot(new_data[col_name].dropna(), vert=False)
        plt.title(f"Box Plot for {col_name}")
        plt.show()
    except: pass

def scatter_plot_graphical(data):
    # Simplified for single column vs index
    new_data = data.select_dtypes(include=['number'])
    num_col = new_data.columns.tolist()
    for i, col in enumerate(num_col, 1): print(f"{i}. {col}")
    try:
        idx = int(input("Select column number to plot: ")) - 1
        col_name = num_col[idx]
        plt.figure(figsize=(7, 4))
        plt.scatter(range(len(new_data[col_name])), new_data[col_name])
        plt.title(f"Scatter Plot for {col_name}")
        plt.show()
    except: pass

def histogram_graphical(data):
    new_data = data.select_dtypes(include=['number'])
    num_col = new_data.columns.tolist()
    for i, col in enumerate(num_col, 1): print(f"{i}. {col}")
    try:
        idx = int(input("Select column number to plot: ")) - 1
        col_name = num_col[idx]
        plt.figure(figsize=(7, 4))
        plt.hist(new_data[col_name].dropna(), bins=20)
        plt.title(f"Histogram for {col_name}")
        plt.show()
    except: pass