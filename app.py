from flask import Flask, jsonify
from controllers.fib_controller import fib_bp

def create_app():
    """
    Application factory function to create and configure the Flask app.
    
    Returns:
        Flask: The configured Flask application
    """
    app = Flask(__name__)
    
    # Register blueprints
    app.register_blueprint(fib_bp)
    
    # Root endpoint
    @app.route('/')
    def index():
        return jsonify({
            'message': 'Fibonacci API',
            'endpoints': {
                'recursive': '/api/fib/recursive/<n>',
                'iterative': '/api/fib/iterative/<n>'
            }
        })
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
