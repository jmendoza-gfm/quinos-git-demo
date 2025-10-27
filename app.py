from flask import Flask, render_template, send_from_directory
import importlib
from endpoints import __all__ as endpoint_modules  # ['metrics', 'charts', ...]


def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    
    # Register all blueprints
    for name in endpoint_modules:
        module = importlib.import_module(f'endpoints.{name}')
        bp = getattr(module, 'bp', None)
        if bp:
            app.register_blueprint(bp)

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