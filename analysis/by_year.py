"""
Analysis: Papers by Year
"""

import pandas as pd
import os


def papers_by_year():
    """
    Get paper counts grouped by publication year
    
    Returns:
        list: List of dicts with 'year' and 'count' keys
    """
    try:
        # Get data directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        data_dir = os.path.join(current_dir, '..', 'data', 'sample')
        file_path = os.path.join(data_dir, 'papers_by_year.csv')
        
        print(f"[DEBUG] Looking for file: {file_path}")
        
        # Check if file exists
        if not os.path.exists(file_path):
            print(f"[WARNING] File not found: {file_path}")
            print("[INFO] Using sample data instead")
            
            # Return sample data if file doesn't exist
            return [
                {"year": 2020, "count": 465},
                {"year": 2021, "count": 275},
                {"year": 2022, "count": 189},
                {"year": 2023, "count": 98},
                {"year": 2024, "count": 45}
            ]
        
        # Read CSV file
        df = pd.read_csv(file_path)
        
        print(f"[DEBUG] Columns in CSV: {df.columns.tolist()}")
        print(f"[DEBUG] Rows: {len(df)}")
        
        # Handle different column names
        if 'year' not in df.columns:
            # Try common alternatives
            if 'Year' in df.columns:
                df = df.rename(columns={'Year': 'year'})
            elif 'publication_year' in df.columns:
                df = df.rename(columns={'publication_year': 'year'})
            else:
                # Use the first column as 'year'
                first_col = df.columns[0]
                print(f"[WARNING] 'year' column not found, using '{first_col}' instead")
                df = df.rename(columns={first_col: 'year'})
        
        if 'count' not in df.columns:
            # Try common alternatives
            if 'Count' in df.columns:
                df = df.rename(columns={'Count': 'count'})
            elif 'paper_count' in df.columns:
                df = df.rename(columns={'paper_count': 'count'})
            elif 'num_papers' in df.columns:
                df = df.rename(columns={'num_papers': 'count'})
            else:
                # Use the second column as 'count'
                second_col = df.columns[1] if len(df.columns) > 1 else df.columns[0]
                print(f"[WARNING] 'count' column not found, using '{second_col}' instead")
                df = df.rename(columns={second_col: 'count'})
        
        # Ensure year is integer
        df['year'] = df['year'].astype(int)
        df['count'] = df['count'].astype(int)
        
        # Convert to list of dicts
        result = df[['year', 'count']].to_dict('records')
        
        print(f"[DEBUG] Returning {len(result)} years")
        
        return result
        
    except Exception as e:
        print(f"[ERROR] Failed to load papers by year: {str(e)}")
        
        # Return sample data on error
        return [
            {"year": 2020, "count": 465},
            {"year": 2021, "count": 275},
            {"year": 2022, "count": 189},
            {"year": 2023, "count": 98},
            {"year": 2024, "count": 45}
        ]


if __name__ == "__main__":
    # Test the function
    data = papers_by_year()
    print("\nPapers by Year:")
    for item in data:
        print(f"  {item['year']}: {item['count']}")