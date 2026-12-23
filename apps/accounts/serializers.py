from django.contrib.auth.password_validation import validate_password
from django.db.models.functions.window import NthValue
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from apps.accounts.models import User


class CreateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("email", "password")
        extra_kwargs = {"password": {"write_only": True}}

    def validate_password(self, value: str) -> str:
        # Проверка сложности пароля через стандартные валидаторы Django
        validate_password(value)

        return value

    def create(self, validated_date):
        # Создаём пользователя и хешируем пароль через set_password
        user = User(email=validated_date["email"])
        user.set_password(validated_date["password"])
        user.save()

        return user


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Добавляем пользовательские данные в полезную нагрузку
        if user.is_staff:
            token["group"] = "admin"
        else:
            token["group"] = "user"
            token["role"] = user.account_type

        return token
