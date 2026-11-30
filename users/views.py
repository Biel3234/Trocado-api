from rest_framework.generics import CreateAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny

from .serializers import RegisterUserSerializer, MeUserSerializer
from .models import User

class RegisterUserView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterUserSerializer
    permission_classes = [AllowAny]

class MeUserView(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = MeUserSerializer

    def get_object(self):
        return self.request.user
