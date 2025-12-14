import detect_outliers as do
import pandas as pd
from sklearn.ensemble import IsolationForest

def z_score_remove(data):
    original_len = len(data)
    print("\nSelect columns to REMOVE outliers from:")
    # Pass 'Z-score' so table matches reality
    cols_to_check, high_risk = do.select_columns_with_suggestion(data, method='Z-score')
    
    if not cols_to_check: return data

    # WARNING SYSTEM
    for col in cols_to_check:
        if col in high_risk:
            print(f"\n⚠️ WARNING: Column '{col}' has many outliers (>1.5%).")
            print("Suggestion: Replacing is better than Removing to avoid data loss.")
            confirm = input(f"Do you still want to REMOVE rows based on '{col}'? (y/n): ")
            if confirm.lower() != 'y':
                print(f"Skipping removal for '{col}'.")
                cols_to_check.remove(col)

    if not cols_to_check: 
        print("No columns selected for action.")
        return data

    # Applying Logic
    for col_name in cols_to_check:
        col_data = data[col_name]
        med = pd.Series.median(col_data)
        mad = (abs(col_data - med)).median()
        if mad == 0: continue
        
        modified_z = 0.6745 * (col_data - med) / mad
        # Filter: Keep rows where Z <= 3.5
        data = data[abs(modified_z) <= 3.5]
    
    per = (1 - len(data) / original_len) * 100
    print(f"\nAction Complete. Total Rows Removed: {per:.2f}% (Remaining: {len(data)})")
    return data

def IQR_remove(data):
    original_len = len(data)
    print("\nSelect columns to REMOVE outliers from:")
    cols_to_check, high_risk = do.select_columns_with_suggestion(data, method='IQR')
    
    if not cols_to_check: return data

    for col in cols_to_check:
        if col in high_risk:
            print(f"\n⚠️ WARNING: Column '{col}' has high outliers.")
            confirm = input(f"Do you still want to REMOVE rows based on '{col}'? (y/n): ")
            if confirm.lower() != 'y':
                cols_to_check.remove(col)
    
    if not cols_to_check: return data

    for col_name in cols_to_check:
        col_data = data[col_name]
        Q1 = col_data.quantile(0.25)
        Q3 = col_data.quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        
        data = data[(col_data >= lower) & (col_data <= upper)]
        
    per = (1 - len(data) / original_len) * 100
    print(f"\nAction Complete. Total Rows Removed: {per:.2f}% (Remaining: {len(data)})")
    return data

def Isolation_Forest1(data):
    original_len = len(data)
    print("\nSelect columns to REMOVE outliers from:")
    cols_to_check, high_risk = do.select_columns_with_suggestion(data, method='Isolation Forest')

    if not cols_to_check: return data
    
    for col_name in cols_to_check:
        col_data = data[[col_name]]
        iso_forest = IsolationForest(contamination=0.05, random_state=42)
        preds = iso_forest.fit_predict(col_data)
        data = data[preds == 1]

    per = (1 - len(data) / original_len) * 100
    print(f"\nAction Complete. Total Rows Removed: {per:.2f}%")
    return data