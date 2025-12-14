import os
import pandas as pd

def csv_file_save(path, data):
    # 1. Clean up quotes if user drag-and-dropped
    path = path.strip('"').strip("'").strip()

    # 2. Check if the path is a directory (Folder)
    if os.path.isdir(path):
        # If it's a folder, automatically add a filename
        print(f"Note: You provided a folder path. Adding filename automatically.")
        path = os.path.join(path, "cleaned_data.csv")
    
    # 3. Check if path ends with .csv, if not, add it
    if not path.lower().endswith('.csv'):
        path += '.csv'

    # 4. Save the file
    try:
        data.to_csv(path, index=False)
        print("------------------------------------------------------")
        print(f" Success! File saved at:\n{path}")
        print("------------------------------------------------------")
    except PermissionError:
        print(f" Error: Permission Denied! Close the file if it's open, or check folder permissions.")
    except Exception as e:
        print(f" Error saving data: {e}")