from flask import Blueprint, jsonify

bp = Blueprint('api', __name__)

@bp.route("/api/hello")
def hello():
    return jsonify({"message":"Hello from flask!"})
    