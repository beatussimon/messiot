from rest_framework import viewsets, permissions
from .models import User, Role, UserRole
from users.serializers import UserSerializer, RoleSerializer, UserRoleSerializer
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model

User = get_user_model()

class SignupView(APIView):
    permission_classes = []  # public

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {"message": "User created successfully", "user": serializer.data},
            status=status.HTTP_201_CREATED
        )
# ---- Users ----
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]  # only admins manage users
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return User.objects.all()
        # Optional: regular users see only themselves
        return User.objects.filter(id=user.id)


# ---- Roles ----
class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [permissions.IsAdminUser]  # only admins manage roles


# ---- UserRoles ----
class UserRoleViewSet(viewsets.ModelViewSet):
    queryset = UserRole.objects.all()
    serializer_class = UserRoleSerializer
    permission_classes = [permissions.IsAdminUser]  # only admins assign roles
