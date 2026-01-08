
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_optimized_data():
    dates = pd.date_range(start='2024-01-01', periods=24*7, freq='H') # 1 week
    data = []
    
    # Define 3 distinct profiles
    profiles = ['Morning', 'Evening', 'Leak']
    
    for i in range(1, 41): # 40 Devices
        device_id = f"METER_{1000+i}"
        profile = profiles[i % 3] # Distribute evenly
        
        for date in dates:
            hour = date.hour
            base_noise = np.random.normal(0, 2)
            
            if profile == 'Morning':
                # Peak 6-9 AM
                if 6 <= hour <= 9:
                    consume = np.random.normal(100, 10)
                else:
                    consume = np.random.normal(5, 2)
                    
            elif profile == 'Evening':
                # Peak 18-21 PM
                if 18 <= hour <= 21:
                    consume = np.random.normal(120, 15)
                else:
                    consume = np.random.normal(5, 2)
                    
            elif profile == 'Leak':
                # Constant leak
                consume = np.random.normal(50, 5) # High baseline
                
            # Add anomalies occasionally
            if random.random() < 0.01:
                consume += 200
                
            consume = max(0, consume + base_noise)
            
            data.append({
                'time': date,
                'deviceId': device_id,
                'consume': round(consume, 2)
            })
            
    df = pd.DataFrame(data)
    df.to_csv("optimized_test_data.csv", index=False)
    print("Generated optimized_test_data.csv with 3 distinct clusters.")

if __name__ == "__main__":
    generate_optimized_data()
