from flask import Flask, render_template, send_from_directory
from endpoints import health, metrics, charts, task1
import os

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    
    # Register blueprints
    app.register_blueprint(health.bp)
    app.register_blueprint(metrics.bp)
    app.register_blueprint(charts.bp)
    app.register_blueprint(task1.bp)
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/favicon.ico')
    def favicon():
        return '', 204  # Return empty response with "No Content" status
    
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)