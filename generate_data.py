import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_sample_data():
    """Generate sample CSV data for testing"""
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Generate 30 days of hourly data
    start_date = datetime.now() - timedelta(days=30)
    end_date = datetime.now()
    dates = pd.date_range(start=start_date, end=end_date, freq='h')
    
    # Generate realistic-looking metrics data with trend and noise
    base_value = 100
    trend = np.linspace(0, 20, len(dates))  # Upward trend
    seasonal = 10 * np.sin(2 * np.pi * np.arange(len(dates)) / 24)  # Daily pattern
    noise = np.random.normal(0, 3, len(dates))  # Random noise
    
    values = base_value + trend + seasonal + noise
    
    # Create DataFrame
    df = pd.DataFrame({
        'timestamp': dates.strftime('%Y-%m-%dT%H:%M:%S'),
        'value': np.round(values, 2)
    })
    
    # Save to CSV
    df.to_csv('data/metrics.csv', index=False)
    print(f"Generated {len(df)} data points and saved to data/metrics.csv")

if __name__ == "__main__":
    generate_sample_data()