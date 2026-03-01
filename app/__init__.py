from flask import Flask
from flask_cors import CORS

def create_app():
    """Factory function para crear la aplicación Flask"""
    app = Flask(__name__)
    CORS(app)
    
    # Configuración
    app.config['JSON_SORT_KEYS'] = False
    
    # Registrar blueprints
    from app.routes import api_bp
    app.register_blueprint(api_bp)
    
    return app
