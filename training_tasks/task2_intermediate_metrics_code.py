# Task 2: Add New Metrics Endpoint (Intermediate)
# Add this code to endpoints/metrics.py

# Import necessary libraries
from flask import Blueprint, jsonify
import pandas as pd
import os

bp = Blueprint('metrics', __name__)


@bp.route('/api/metrics/summary')
def get_metrics_summary():
    """
    TODO: Implement this endpoint to return summary statistics
    
    Expected return format:
    {
        'count': <number of data points>,
        'average': <mean value>,
        'min': <minimum value>,
        'max': <maximum value>,
        'metric_name': <name of the metric>
    }
    """
    # Read CSV data
    csv_path = os.path.join('data', 'metrics.csv')
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        
        # TODO: Calculate summary statistics
        summary = {
            'count': len(df),
            'average': df['value'].mean(),
            'min': df['value'].min(),
            'max': df['value'].max(),
            'metric_name': 'sample_metric',
            'generated_by': '[Your Name]'  # Add your name here
        }
        
        return jsonify(summary)
    
    return jsonify({'error': 'No data available'}), 404


@bp.route('/api/metrics/personal')  
def get_personal_metrics():
    """
    TODO: Create your own custom endpoint
    This could return filtered data, transformed data, or any creative variation
    """
    # Your implementation here
    pass


# TODO: Move this file to endpoints/metrics_summary.py when done