from django.contrib.auth import get_user_model, logout, login
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from apps.users.serializator import UserSerializer

User = get_user_model()

class RegisterUsersView(APIView):
    permission_classes = [AllowAny,]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({"message": 'User created successfully', "user": serializer.data}, status=status.HTTP_201_CREATED)


class UpdateUsersView(APIView):
    permission_classes = [IsAuthenticated,]

    def patch(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({"message": 'User updated successfully', "user": serializer.data}, status=status.HTTP_200_OK)


class GetUserInfoView(APIView):
    permission_classes = [IsAuthenticated,]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response({"message": 'Вот инфа про ваш аккаунт', 'info': serializer.data}, status=status.HTTP_200_OK)

class LoginUsersView(APIView):
    permission_classes = [AllowAny,]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        se