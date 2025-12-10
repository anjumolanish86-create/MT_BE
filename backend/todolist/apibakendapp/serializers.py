from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task


# ========== USER SIGNUP SERIALIZER ==========
class SignupSerializer(serializers.ModelSerializer):
    # we expect: name, email, password from frontend
    name = serializers.CharField(write_only=True)
    email = serializers.EmailField(write_only=True)
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['name', 'email', 'password']

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already in use.")
        return value

    def create(self, validated_data):
        name = validated_data.pop('name')
        email = validated_data.pop('email')
        password = validated_data.pop('password')

        # Use email as username to keep it simple
        user = User(
            username=email,
            email=email,
            first_name=name,  # you can also split to first/last if needed
        )
        user.set_password(password)  # password hashing (no bcrypt manually)
        user.save()
        return user


# ========== LOGIN SERIALIZER ==========
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=6)


# ========== TASK SERIALIZER ==========
class TaskSerializer(serializers.ModelSerializer):
    # user should not be set from frontend
    user = serializers.ReadOnlyField(source='user.id')

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'user', 'created_at', 'updated_at']

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("Title cannot be empty.")
        return value
