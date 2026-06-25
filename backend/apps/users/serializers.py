from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import UserProfile, Direction, Service, Section

User = get_user_model()


class DirectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Direction
        fields = ['id', 'name', 'code', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class ServiceSerializer(serializers.ModelSerializer):
    direction_name = serializers.CharField(source='direction.name', read_only=True)
    
    class Meta:
        model = Service
        fields = ['id', 'direction', 'direction_name', 'name', 'code', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class SectionSerializer(serializers.ModelSerializer):
    service_name = serializers.CharField(source='service.name', read_only=True)
    
    class Meta:
        model = Section
        fields = ['id', 'service', 'service_name', 'name', 'code', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    direction_name = serializers.CharField(source='direction.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    section_name = serializers.CharField(source='section.name', read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                  'fonction', 'phone', 'nif', 'ninu', 'direction', 'direction_name', 
                  'service', 'service_name', 'section', 'section_name',
                  'is_2fa_enabled', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 
                  'fonction', 'phone', 'nif', 'ninu', 'direction', 'service', 'section',
                  'password', 'password_confirm']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Passwords do not match")
        
        # Validate NIF format (xxx-xxx-xxx-x)
        if attrs.get('nif'):
            nif = attrs['nif']
            if len(nif) != 12 or nif[3] != '-' or nif[7] != '-' or nif[11] != '-':
                raise serializers.ValidationError({"nif": "NIF must be in format xxx-xxx-xxx-x"})
        
        # Validate NINU format (10 digits)
        if attrs.get('ninu'):
            ninu = attrs['ninu']
            if len(ninu) != 10 or not ninu.isdigit():
                raise serializers.ValidationError({"ninu": "NINU must be 10 digits"})
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = ['user', 'address', 'region', 'profile_picture', 
                  'bio', 'emergency_contact', 'emergency_phone']


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField()
    new_password = serializers.CharField(min_length=8)
    new_password_confirm = serializers.CharField()
    
    def validate(self, attrs):
        if attrs['new_password'] != attrs['new_password_confirm']:
            raise serializers.ValidationError("Passwords do not match")
        return attrs


class Enable2FASerializer(serializers.Serializer):
    code = serializers.CharField(max_length=6)
