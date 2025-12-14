import pandas as pd
import detect_outliers as do

def z_score_replace(data):
    print("\nSelect columns to REPLACE outliers in:")
    cols_to_check, _ = do.select_columns_with_suggestion(data, method='Z-score')
    
    if not cols_to_check: return data

    choice = int(input("\nHow to replace?\n1. Replace with Median\n2. Replace with Mean\nChoice: "))
    
    count_total = 0
    for col_name in cols_to_check:
        col_data = data[col_name]
        med = pd.Series.median(col_data)
        mad = (abs(col_data - med)).median()
        if mad == 0: continue
        
        modified_z = 0.6745 * (col_data - med) / mad
        outlier_indices = abs(modified_z) > 3.5
        
        count_total += outlier_indices.sum()
        
        if choice == 1:
            data.loc[outlier_indices, col_name] = med
        elif choice == 2:
            data.loc[outlier_indices, col_name] = col_data.mean()
            
    print(f"Replacement complete. {count_total} values replaced.")
    return data

def IQR_replace(data):
    print("\nSelect columns to REPLACE outliers in:")
    cols_to_check, _ = do.select_columns_with_suggestion(data, method='IQR')
    
    if not cols_to_check: return data
    
    choice = int(input("\nHow to replace?\n1. Replace with Median\n2. Replace with Mean\nChoice: "))

    count_total = 0
    for col_name in cols_to_check:
        col_data = data[col_name]
        Q1 = col_data.quantile(0.25)
        Q3 = col_data.quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        
        outlier_indices = (col_data < lower) | (col_data > upper)
        count_total += outlier_indices.sum()

        if choice == 1:
            data.loc[outlier_indices, col_name] = col_data.median()
        elif choice == 2:
            data.loc[outlier_indices, col_name] = col_data.mean()
            
    print(f"Replacement complete. {count_total} values replaced.")
    return data

def Box_plot_Rule_replace(data):
    # Box plot uses IQR logic internally for replacement
    return IQR_replace(data)