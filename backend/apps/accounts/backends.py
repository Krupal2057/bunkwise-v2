from django.contrib.auth.backends import ModelBackend

from .models import User
from .utils import clean_mobile


class IdentifierBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None or password is None:
            return None
        identifier = username.strip().lower()
        mobile = clean_mobile(identifier)

        if "@" in identifier:
            lookup = {"email": identifier}
        elif mobile.isdigit():
            lookup = {"mobile": mobile}
        else:
            lookup = {"username": identifier}

        user = User.objects.filter(**lookup).first()
        if user is None:
            User().set_password(password)  # spend similar time
            return None
        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None