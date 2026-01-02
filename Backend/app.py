import sys
import os
from flask import Flask, jsonify, request
from flask_cors import CORS

# 1. SETUP PATH
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

# Import menggunakan path relatif terhadap folder Backend
import config as Config
from routes.api_routes import api_bp
from routes.web_routes import web_bp

def create_app():
    """Factory function untuk inisialisasi aplikasi Flask."""
    
    # 2. DEFINISI APP & PATH ASET
    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, 'templates'),
        static_folder=os.path.join(BASE_DIR, 'static')
    )
    
    app.config.from_object(Config.Config)
    
    # Mengaktifkan CORS agar frontend bisa akses backend
    CORS(app) 
    
    # 3. REGISTER BLUEPRINTS
    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp, url_prefix='/api')

    # 4. ERROR HANDLERS
    @app.errorhandler(404)
    def not_found(e):
        if request.path.startswith('/api/'):
            return jsonify({
                "error": "Endpoint API tidak ditemukan",
                "path": request.path
            }), 404
        return "<h1>404 - Halaman Tidak Ditemukan</h1>", 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({
            "error": "Internal Server Error", 
            "message": str(e)
        }), 500

    return app

if __name__ == "__main__":
    app = create_app()
    PORT = 8000 
    
    print("="*60)
    print(f"🚀 DIABETES PREDICTION SYSTEM BERJALAN DI PORT {PORT}")
    print("="*60)
    print(f"📄 Dashboard  : http://127.0.0.1:{PORT}/")
    print(f"🔌 API Health : http://127.0.0.1:{PORT}/api/health")
    print("="*60)
    
    app.run(host='127.0.0.1', port=PORT, debug=True)