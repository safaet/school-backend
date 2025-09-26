from rest_framework import serializers
from users.models import Teacher, CustomUser
from django.contrib.auth.password_validation import validate_password

class TeacherRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = CustomUser
        fields = ('first_name', 'last_name', 'username', 'password', 'password2', 'email')
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."}) 
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')  # Remove password2 before creating user
        user = CustomUser.objects.create_user(**validated_data)
        return user

class TeacherSerializer(serializers.ModelSerializer):
    user = TeacherRegistrationSerializer()

    class Meta:
        model = Teacher
        fields = ('user', 'department', 'photo')

    def create(self, validated_data):
        user_data = validated_data.pop('user')
        user_serializer = TeacherRegistrationSerializer(data=user_data)
        user_serializer.is_valid(raise_exception=True)
        user = user_serializer.save()
        teacher, created = Teacher.objects.update_or_create(user=user, **validated_data)
        return teacher
