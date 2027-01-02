import re
from collections.abc import Mapping

from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from rest_framework import serializers

from apps.accounts.models import User


class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    class Meta:
        model = User
        fields = ["id", "username", "email", "mobile", "roll_number",
                  "first_name", "last_name", "password"]

    def to_internal_value(self, data):
        # clean the input BEFORE the field checks run
        if isinstance(data, Mapping):
            data = data.copy()

            for key in ("username", "email"):
                if isinstance(data.get(key), str):
                    data[key] = data[key].strip().lower()

            mobile = data.get("mobile")
            if isinstance(mobile, str):
                mobile = re.sub(r"[\s-]", "", mobile)  # any spaces and dashes
                data["mobile"] = mobile.removeprefix("+91")

        return super().to_internal_value(data)

    def validate(self, attrs):
        details = {k: v for k, v in attrs.items() if k != "password"}
        try:
            validate_password(attrs["password"], user=User(**details))
        except ValidationError as error:
            raise serializers.ValidationError({"password": error.messages})
        return attrs

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)