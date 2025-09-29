from rest_framework import serializers
from django.contrib.auth.models import User


class AdminUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_superuser')

class AdminPasswordResetSerializer(serializers.Serializer):
    new_password = serializers.CharField(write_only=True)

    def validate_new_password(self, value):
        # Use Django's built-in password validators
        from django.contrib.auth.password_validation import validate_password
        validate_password(value)
        return value
