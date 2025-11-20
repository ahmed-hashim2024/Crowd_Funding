from rest_framework import serializers
from .models import User, Project
from django.contrib.auth.hashers import make_password

class RegistrationSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'mobile_phone', 'password', 'confirm_password']
        extra_kwargs = {'password': {'write_only': True}}

    def validate(self, data):
        # Password Match Check
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return data

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        # Password encryption
        validated_data['password'] = make_password(validated_data['password'])
        # Automatically generate a username based on email (because AbstractUser requires it)
        validated_data['username'] = validated_data['email']
        return super(RegistrationSerializer, self).create(validated_data)

class ProjectSerializer(serializers.ModelSerializer):
    # To make the owner field read-only (set automatically)
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Project
        fields = '__all__'

    def validate(self, data):
        # Verify that the expiry date is after the start date
        start = data.get('start_time')
        end = data.get('end_time')
        if start and end:
            if end <= start:
                raise serializers.ValidationError({"end_time": "End time must be after start time."})
        return data