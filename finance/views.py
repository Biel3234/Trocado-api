from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListCreateAPIView

from .serializers import AccountSerializer
from .models import Account


class AccountListCreateView(ListCreateAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Account.objects.filter(user = self.request.user)

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)