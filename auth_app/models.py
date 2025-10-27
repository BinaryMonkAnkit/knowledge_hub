# auth_app/models.py

from mongoengine import Document, StringField, EmailField, IntField, ValidationError, DateTimeField
from datetime import datetime
import re

class User(Document):
    username = StringField(required=True, unique=True)
    email = EmailField(required=True, unique=True)  # Better email validation
    password = StringField(required=True)
    created_at = DateTimeField(default=datetime.utcnow)  # Track when the user was created
    last_login = DateTimeField()  # Optional, for tracking the last login time

    meta = {
        'collection': 'users'  # Explicitly define the collection name in MongoDB
    }

    def set_password(self, raw_password):
        """Hash the password for security. You might want to implement a real hashing method here."""
        self.password = hash_password(raw_password)  # Dummy function, replace with a real hash function

    def validate_username(self, username):
        """Custom validation method for username."""
        if not re.match("^[a-zA-Z0-9_.-]+$", username):
            raise ValidationError("Username may only contain letters, numbers, underscores, and dashes.")
        return username

    def validate_email(self, email):
        """Custom validation method for email format."""
        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
            raise ValidationError("Invalid email address.")
        return email

    def save(self, *args, **kwargs):
        # Validate fields before saving
        self.validate_username(self.username)
        self.validate_email(self.email)

        super(User, self).save(*args, **kwargs)

def hash_password(raw_password):
    """A dummy password hashing function; replace this with a robust hashing library like bcrypt."""
    # For example, use bcrypt here:
    # return bcrypt.hashpw(raw_password.encode('utf-8'), bcrypt.gensalt())
    return raw_password  # Do not store plain passwords in production!

