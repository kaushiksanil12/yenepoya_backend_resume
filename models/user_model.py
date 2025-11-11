from pymongo.collection import Collection

class UserModel:
    def __init__(self, collection: Collection):
        self.collection = collection

    def get_user_by_id(self, user_id):
        return self.collection.find_one({"id": user_id})

    def get_career_goals(self, user_id):
        user = self.get_user_by_id(user_id)
        if not user:
            return []
        return user.get("mentee_profile", {}).get("career_goals", [])

    # You can add more methods here as needed (update_user, add_connection, etc.)

