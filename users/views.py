from rest_framework.generics import CreateAPIView

from .serializers import RegisterUserSerializer
from .models import User

class RegisterUserView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterUserSerializer
