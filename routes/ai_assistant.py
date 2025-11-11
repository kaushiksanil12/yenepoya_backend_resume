from flask import Blueprint, request, jsonify
from pymongo import MongoClient
from models.user_model import UserModel
from utils.pdf_parser import extract_text_from_pdf
from utils.groq_api import analyze_with_groq
from config import Config

ai_bp = Blueprint('ai', __name__)

client = MongoClient(Config.MONGODB_URI)
db = client[Config.DB_NAME]
user_model = UserModel(db[Config.COLLECTION_NAME])

@ai_bp.route('/api/ai/analyze-resume', methods=['POST'])
def analyze_resume():
    user_id = request.form.get('user_id')
    resume = request.files.get('resume')
    if not (user_id and resume):
        return jsonify({"error": "User ID and resume file required"}), 400

    user = user_model.get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    career_goal = user.get("mentee_profile", {}).get("career_goals", ["the chosen career"])[0]

    # Extract text from resume (PDF)
    try:
        resume_text = extract_text_from_pdf(resume)
        print("-- Extracted Resume Text --")
        print(repr(resume_text))
    except Exception as e:
        return jsonify({"error": "Resume extraction error", "details": str(e)}), 500

    # Compose a robust prompt
    prompt = (
        f"This is a resume:\n{resume_text}\n\n"
        f"The user wants to become a {career_goal}. Please analyze the resume and give step-by-step actionable advice for becoming a successful {career_goal}. Respond with detailed suggestions, skills to learn, and next steps."
    )

    # Send to Groq AI for analysis
    ai_response = analyze_with_groq(prompt)
    print("-- Groq Raw Response --")
    print(repr(ai_response))  # Print the full response for debug

    if 'error' in ai_response:
        return jsonify(ai_response), 500

    return jsonify({"recommendations": ai_response.get("response", "No advice generated.")})
