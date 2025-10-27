# articles/models.py

from mongoengine import Document, StringField, ListField, ReferenceField, DateTimeField, DateTimeField
from datetime import datetime

class User(Document):
    username = StringField(required=True, unique=True)
    password = StringField(required=True)

class Article(Document):
    title = StringField(required=True)
    content = StringField(required=True)
    tags = ListField(StringField())
    summary = StringField()
    created_by = ReferenceField(User)  # Link to User object
    created_at = DateTimeField(default=datetime.now)

    meta = {
        'collection': 'articles'  # Specify collection name if needed
    }
