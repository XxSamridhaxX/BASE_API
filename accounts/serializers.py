from django.contrib.auth import authenticate
from rest_framework import serializers
from accounts.models import User

class UserSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        min_length=8,
        max_length=32,
        required=True,
        error_messages={
            "required": "Username is required",
            "min_length": "Username must be more than 8 characters",
            "max_length": "Username must be less than 32 characters"
        }
    )
    
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        max_length=50,
        required=True,
        error_messages={
            "required": "Password is required",
            "min_length": "Password must be more than 8 characters",
            "max_length": "Password must be less than 50 characters"
        }
    )
    
    first_name = serializers.CharField(
        min_length=5,
        max_length=50,
        required=True,
        error_messages={
            "required": "First name is required",
            "min_length": "First name must be more than 5 characters",
            "max_length": "First name must be less than 50 characters"
        }
    )
    
    last_name = serializers.CharField(
        min_length=5,
        max_length=50,
        required=True,
        error_messages={
            "required": "Last name is required",
            "min_length": "Last name must be more than 5 characters",
            "max_length": "Last name must be less than 50 characters"
        }
    )
    
    email = serializers.EmailField(
        min_length=8,
        max_length=50,
        required=True,
        error_messages={
            "required": "Email is required",
            "min_length": "Email must be more than 8 characters",
            "max_length": "Email must be less than 50 characters",
            "invalid": "Enter a valid email address"
        }
    )
    
    phone_number = serializers.RegexField(
        regex=r"^9\d{9}$",
        required=True,
        error_messages={
            "required": "Phone number is required",
            "invalid": "Invalid Phone number format"
        }
    )

    class Meta:
        model = User
        fields = ['username','password','email','first_name','last_name',"email",'phone_number']

    def validate_username(self, value):
        if User.objects.filter(username__iexact = value).exists():
            raise serializers.ValidationError("A User with this Username already exists!!!")
        return value
    
    def validate_email(self, value):
        if User.objects.filter(email__iexact = value).exists():
            raise serializers.ValidationError('A User with this Email already exists!!!')
        else:
            return value
    
    def validate_phone_number(self, value):
        if User.objects.filter(phone_number__iexact = "+977-"+value).exists():
            raise serializers.ValidationError('A User with this Phone Number already exists!!!')
        else:
            return "+977-"+value
     
    def validate(self, validated_data):
        username = validated_data['username']
        password = validated_data['password']
        if authenticate(username= username, password = password):
            raise serializers.ValidationError('User Already Exists')
        return validated_data
    
    def create(self, validated_data):
        user = User.objects.create(**validated_data)
        user.set_password(validated_data["password"])
        user.save()
        return user



        

