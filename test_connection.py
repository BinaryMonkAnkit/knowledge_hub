# test_connection.py

from mongoengine import connect, disconnect, Document, StringField

disconnect()

class TestModel(Document):
    name = StringField()

connect(db='yourdbname', host='localhost', port=27017)

# Create and save a test document
test_doc = TestModel(name="Test Document")
test_doc.save()

# Query the document to see if it was saved successfully
retrieved_doc = TestModel.objects.first()
print(retrieved_doc.name)  # This should output: Test Document
