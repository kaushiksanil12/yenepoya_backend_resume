from flask import Blueprint, jsonify
from pymongo import MongoClient
from models.user_model import UserModel
from config import Config

user_bp = Blueprint('user', __name__)

client = MongoClient(Config.MONGODB_URI)
db = client[Config.DB_NAME]
user_model = UserModel(db[Config.COLLECTION_NAME])

@user_bp.route('/api/user/<user_id>/career_goals', methods=['GET'])
def get_career_goals(user_id):
    career_goals = user_model.get_career_goals(user_id)
    return jsonify({"career_goals": career_goals})

@user_bp.route('/api/user/<user_id>', methods=['GET'])
def get_user(user_id):
    user = user_model.get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)
