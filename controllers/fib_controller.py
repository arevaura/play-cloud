from flask import Blueprint, jsonify, request
from services.fib_service import FibonacciService

# Create a Blueprint for Fibonacci routes
fib_bp = Blueprint('fib', __name__, url_prefix='/api/fib')

@fib_bp.route('/recursive/<int:n>', methods=['GET'])
def get_fib_recursive(n):
    """
    Endpoint to get the nth Fibonacci number using recursion.
    
    Args:
        n: Position in the Fibonacci sequence (from URL)
        
    Returns:
        JSON response with the result or error message
    """
    try:
        result = FibonacciService.fib_recursive(n)
        return jsonify({
            'position': n,
            'value': result,
            'method': 'recursive'
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'An unexpected error occurred'}), 500

@fib_bp.route('/iterative/<int:n>', methods=['GET'])
def get_fib_iterative(n):
    """
    Endpoint to get the nth Fibonacci number using iteration.
    
    Args:
        n: Position in the Fibonacci sequence (from URL)
        
    Returns:
        JSON response with the result or error message
    """
    try:
        result = FibonacciService.fib_iterative(n)
        return jsonify({
            'position': n,
            'value': result,
            'method': 'iterative'
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'An unexpected error occurred'}), 500
