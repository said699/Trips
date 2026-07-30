from django.contrib.auth import get_user_model, authenticate
from django.contrib.auth.models import UserManager
from phonenumber_field.serializerfields import PhoneNumberField
from rest_framework import serializers


User = get_user_model()

class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, required=True)
    phone = PhoneNumberField(required=False, allow_null=True)
    avatar = serializers.ImageField(required=False, allow_null=True)

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data) # type: ignore
        return user


    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        if password:
            instance.set_password(password)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')

        if User.objects.filter(username=username, email=email).exists():
            user = authenticate(request=self.context.get('request'), username=username, password=password)
            if not user:
                raise serializers.ValidationError("Не верные данные!")
        else:
           raise serializers.ValidationError("Пользователя с такими данными нет!")
        data['user'] = user
        return data


