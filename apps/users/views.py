from django.contrib.auth import get_user_model, logout, login
from django.shortcuts import redirect
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.renderers import BrowsableAPIRenderer, JSONRenderer
from rest_framework import status
from apps.users.serializers import UserSerializer, UserLoginSerializer

User = get_user_model()

class RegisterUsersView(APIView):
    permission_classes = [AllowAny,]
    serializer_class = UserSerializer
    parser_classes = (FormParser, MultiPartParser)

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        login(request, user)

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
    serializer_class = UserLoginSerializer

    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']
        login(request, user)

        return Response({"message": "Вы успешно вошли в аккаунт!"}, status=status.HTTP_200_OK)


class LogoutUsersView(APIView):
    permission_classes = [IsAuthenticated,]

    def post(self, request):
        logout(request)
        return Response({"message": "Вы вышли из аккаунта!"}, status=status.HTTP_200_OK)
