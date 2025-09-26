from rest_framework import viewsets, status, permissions
from rest_framework.response import Response
from .models import CustomUser
from .Serializers.StudentSerializers import StudentSerializer
from .Serializers.TeacherSerializers import TeacherSerializer
from .serializers import AdminRegistrationSerializer

class RegistrationViewSet(viewsets.ViewSet):
    permission_classes = [permissions.AllowAny]

    def create(self, request):
        user_type = request.data.get('user_type', 'student')

        if user_type == 'student':
            # separate user data
            user_data = {
                "first_name": request.data.get("first_name"),
                "last_name": request.data.get("last_name"),
                "username": request.data.get("username"),
                "email": request.data.get("email"),
                "password": request.data.get("password"),
                "password2": request.data.get("password2"),
            }
            student_data = {
                "roll_number": request.data.get("roll_number"),
                "photo": request.data.get("photo"),
                "user": user_data
            }
            serializer = StudentSerializer(data=student_data)

        elif user_type == 'teacher':
            serializer = TeacherSerializer(data=request.data)

        elif user_type == 'admin':
            serializer = AdminRegistrationSerializer(data=request.data)

        else:
            return Response({"error": "Invalid user type"}, status=status.HTTP_400_BAD_REQUEST)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

