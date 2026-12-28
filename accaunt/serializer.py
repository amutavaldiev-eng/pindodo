from rest_framework import serializers
from .models import *
from django.contrib.auth.password_validation import validate_password

class RegisterSerilaizer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    class Meta:
        model = CustomUser
        fields = ['id','username','phone','role','password','password2']

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError('pass word not match')
        return data

    def create(self, data):
        user = CustomUser.objects.create_user(
            username=data['username'],
            password=data['password'],
            phone=data.get('phone'),
            role=data.get('role', 'buyer'))
        return user