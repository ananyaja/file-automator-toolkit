"""
Unifier: A utility script to combine and merge data files, logs, or directory streams.
"""

import pandas as pd
from pathlib import Path

def unify_csv_files(input_dir: str, output_file: str):
    base_path = Path(input_dir)
    csv_files = list(base_path.glob("*.csv"))
    
    if not csv_files:
        print(f"No CSV files found in {input_dir}")
        return
        
    df_list = [pd.read_csv(file) for file in csv_files]
    unified_df = pd.concat(df_list, ignore_index=True)
    unified_df.to_csv(output_file, index=False)
    print(f"Successfully unified {len(csv_files)} files into {output_file}")

if __name__ == "__main__":
    print("Unifier utility ready.")
