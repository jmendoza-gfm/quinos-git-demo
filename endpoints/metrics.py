from flask import Blueprint, jsonify
import pandas as pd
import os

bp = Blueprint('metrics', __name__)

@bp.route('/api/metrics')
def get_metrics():
    # Read CSV data
    csv_path = os.path.join('data', 'metrics.csv')
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        # Convert to JSON format
        data = {
            'name': 'sample_metric',
            'points': df[['timestamp', 'value']].values.tolist()
        }
        return jsonify(data)
    return jsonify({'name': 'sample_metric', 'points': []})