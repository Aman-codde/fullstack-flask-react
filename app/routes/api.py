from flask import Blueprint, request, jsonify

api_bp = Blueprint('api', __name__)

@api_bp.route('/sample', methods=['POST'])
def sample_api():
    data = request.json
    return jsonify({"received": data}), 200
