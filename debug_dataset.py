import pandas as pd
import sys

def check_dataset(file_path):
    print(f"Checking {file_path}...")
    try:
        df = pd.read_csv(file_path)
        print(f"Columns: {list(df.columns)}")
        
        mapping = {
            'meter_id': 'deviceId',
            'timestamp': 'time',
            'volume_total': 'totalConsume',
            'flow_rate': 'consume'
        }
        df.rename(columns=mapping, inplace=True)
        print(f"Columns after renaming: {list(df.columns)}")
        
        if 'userId' not in df.columns and 'deviceId' in df.columns:
            df['userId'] = df['deviceId']
            print("Added userId from deviceId")
            
        required_cols = {'userId', 'deviceId', 'time', 'consume', 'totalConsume'}
        if not required_cols.issubset(df.columns):
            missing = required_cols - set(df.columns)
            print(f"ERROR: Missing columns: {missing}")
        else:
            print("SUCCESS: Dataset is valid for upload.")
            
    except Exception as e:
        print(f"ERROR: Exception reading file: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        check_dataset(sys.argv[1])
    else:
        check_dataset("synthetic_daiad_data.csv")
