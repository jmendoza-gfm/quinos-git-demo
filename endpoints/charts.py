from flask import Blueprint, render_template, render_template_string
from bokeh.plotting import figure
from bokeh.embed import components
from bokeh.models import ColumnDataSource
from bokeh.resources import CDN
import pandas as pd
import os
from datetime import datetime, timedelta
import numpy as np

bp = Blueprint('charts', __name__)

def get_chart_data():
    """Helper function to get chart data"""
    csv_path = os.path.join('data', 'metrics.csv')
    
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df['datetime'] = pd.to_datetime(df['timestamp'])
    else:
        # Generate dummy data if CSV doesn't exist
        dates = pd.date_range(start=datetime.now() - timedelta(days=7), 
                             end=datetime.now(), freq='H')
        values = np.random.randn(len(dates)).cumsum() + 100
        df = pd.DataFrame({
            'datetime': dates,
            'value': values
        })
    return df

@bp.route('/chart')
def chart_page():
    # Get data
    df = get_chart_data()
    
    # Create Bokeh plot
    p = figure(
        title="Metrics Dashboard",
        x_axis_label='Time',
        y_axis_label='Value',
        x_axis_type='datetime',
        width=800,
        height=400,
        tools="pan,wheel_zoom,box_zoom,reset,save"
    )
    
    source = ColumnDataSource(df)
    p.line('datetime', 'value', source=source, line_width=2, color='blue')
    p.scatter('datetime', 'value', source=source, size=5, color='blue', alpha=0.6)
    
    # Generate components for embedding
    script, div = components(p)
    
    # Use Bokeh's CDN resources to ensure version compatibility
    bokeh_css = CDN.render_css()
    bokeh_js = CDN.render_js()
    
    # Custom template with proper Bokeh integration
    template = """
    {% extends "base.html" %}
    {% block content %}
    <h1>Interactive Charts</h1>
    <p>Real-time metrics visualization powered by Bokeh</p>
    
    {{ bokeh_css|safe }}
    {{ bokeh_js|safe }}
    
    <div id="chart-container">
        {{ div|safe }}
    </div>
    
    {{ script|safe }}
    {% endblock %}
    """
    
    return render_template_string(template, 
                                script=script, 
                                div=div, 
                                bokeh_css=bokeh_css, 
                                bokeh_js=bokeh_js)