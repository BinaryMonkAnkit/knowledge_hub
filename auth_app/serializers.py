# auth_app/serializers.py

from rest_framework import serializers
from django.contrib.auth.models import User  # Ensure you are using the correct User model
from django.core.exceptions import ValidationError

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']  # Include email if applicable
        extra_kwargs = {
            'password': {'write_only': True},
            'email': {'required': True}  # Make email required, adjust based on your model
        }

    def create(self, validated_data):
        # Create user instance without saving
        user = User(**validated_data)
        user.set_password(validated_data['password'])  # Hash the password
        user.save()  # Save the user to the database
        return user

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists.")
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value
