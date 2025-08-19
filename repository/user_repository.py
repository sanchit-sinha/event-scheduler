from models.user import User

class UserRepository:
    #singleton
    instance = None
    __user_store = {}

    def __new__(cls):
        if not cls.instance:
            cls.instance = super(UserRepository, cls).__new__(cls)
        return cls.instance
    
    def create_user(self, user_data):
        user = User(**user_data)
        UserRepository.__user_store[user.user_id] = user
        return user


    def get_user(self, user_id: str):
        if user_id not in UserRepository.__user_store:
            return None
        return UserRepository.__user_store.get(user_id)