from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, id, name='John Doe'):
        self.id = id
        self.name = name

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        return self

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def get_id(self):
        return self.id

    def is_authenticated(self):
        return True

    def set_name(self, name):
        self.name = name
        return self

    def name(self):
        return self.name