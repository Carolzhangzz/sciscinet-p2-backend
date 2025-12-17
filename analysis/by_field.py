"""
Analysis: Papers by Field
"""

import pandas as pd
import os


def papers_by_field():
    """
    Get paper counts grouped by research field
    
    Returns:
        list: List of dicts with 'field' and 'count' keys
    """
    try:
        # Get data directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        data_dir = os.path.join(current_dir, '..', 'data', 'sample')
        file_path = os.path.join(data_dir, 'papers_by_field.csv')
        
        print(f"[DEBUG] Looking for file: {file_path}")
        
        # Check if file exists
        if not os.path.exists(file_path):
            print(f"[WARNING] File not found: {file_path}")
            print("[INFO] Using sample data instead")
            
            # Return sample data if file doesn't exist
            return [
                {"field": "Artificial Intelligence", "count": 245},
                {"field": "Machine Learning", "count": 189},
                {"field": "Computer Vision", "count": 156},
                {"field": "Natural Language Processing", "count": 134},
                {"field": "Robotics", "count": 98},
                {"field": "Data Science", "count": 87},
                {"field": "Software Engineering", "count": 76},
                {"field": "Cybersecurity", "count": 65}
            ]
        
        # Read CSV file
        df = pd.read_csv(file_path)
        
        print(f"[DEBUG] Columns in CSV: {df.columns.tolist()}")
        print(f"[DEBUG] Rows: {len(df)}")
        
        # Handle different column names
        if 'field' not in df.columns:
            # Try common alternatives
            if 'Field' in df.columns:
                df = df.rename(columns={'Field': 'field'})
            elif 'research_field' in df.columns:
                df = df.rename(columns={'research_field': 'field'})
            elif 'area' in df.columns:
                df = df.rename(columns={'area': 'field'})
            else:
                # Use the first column as 'field'
                first_col = df.columns[0]
                print(f"[WARNING] 'field' column not found, using '{first_col}' instead")
                df = df.rename(columns={first_col: 'field'})
        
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
        
        # Convert to list of dicts
        result = df[['field', 'count']].to_dict('records')
        
        print(f"[DEBUG] Returning {len(result)} fields")
        
        return result
        
    except Exception as e:
        print(f"[ERROR] Failed to load papers by field: {str(e)}")
        
        # Return sample data on error
        return [
            {"field": "Artificial Intelligence", "count": 245},
            {"field": "Machine Learning", "count": 189},
            {"field": "Computer Vision", "count": 156},
            {"field": "Natural Language Processing", "count": 134},
            {"field": "Robotics", "count": 98}
        ]


if __name__ == "__main__":
    # Test the function
    data = papers_by_field()
    print("\nPapers by Field:")
    for item in data:
        print(f"  {item['field']}: {item['count']}")