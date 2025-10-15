from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from nl_to_sql_offline import OfflineNLToSQLConverter
from sql_to_relational_algebra import SQLToRelationalAlgebra

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

nl_converter = OfflineNLToSQLConverter()
algebra_converter = SQLToRelationalAlgebra()


@app.route('/')
def serve_index():
    """Serve the home page."""
    static_folder = app.static_folder or '../frontend'
    return send_from_directory(static_folder, 'index.html')


@app.route('/<path:path>')
def serve_static(path):
    """Serve static files."""
    static_folder = app.static_folder or '../frontend'
    return send_from_directory(static_folder, path)


@app.route('/convert', methods=['POST'])
def convert_query():
    """
    Convert natural language query to SQL and Relational Algebra.
    
    Expected JSON input:
    {
        "query": "natural language question"
    }
    
    Returns JSON:
    {
        "success": true/false,
        "sql": "generated SQL query",
        "relational_algebra": "relational algebra expression",
        "error": "error message if any"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'query' not in data:
            return jsonify({
                'success': False,
                'error': 'Missing query parameter'
            }), 400
        
        natural_language_query = data['query'].strip()
        
        if not natural_language_query:
            return jsonify({
                'success': False,
                'error': 'Query cannot be empty'
            }), 400
        
        sql_query = nl_converter.convert(natural_language_query)
        
        if not sql_query or not sql_query.strip():
            return jsonify({
                'success': False,
                'error': 'Failed to generate SQL query from natural language'
            }), 500
        
        relational_algebra = algebra_converter.convert(sql_query)
        
        if relational_algebra.startswith('Error') or relational_algebra.startswith('Invalid'):
            return jsonify({
                'success': False,
                'error': relational_algebra
            }), 500
        
        return jsonify({
            'success': True,
            'sql': sql_query,
            'relational_algebra': relational_algebra
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
