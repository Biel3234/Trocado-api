from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import User


class RegisterUserSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    class Meta:
        
        model = User
        fields = ['email', 'password', 'password2']

    def validate_password(self, value):
        validate_password(value)
        return value

    def validate(self, attrs):
        if User.objects.filter(email__iexact=attrs['email']).exists():
            raise serializers.ValidationError({'email': 'Este email já está cadastrado.'})
        
        if attrs['password'] != attrs['password2']:
           raise serializers.ValidationError({'password': 'As senhas não coincidem.'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        email = validated_data['email']
        password = validated_data['password']
        
            
        return User.objects.create_user(email=email, password=password)


class MeUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email']
        read_only_fields = ['email']
