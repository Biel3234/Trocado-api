from rest_framework.generics import ListCreateAPIView

from .models import Account
from .serializers import AccountSerializer


class AccountListCreateView(ListCreateAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer

    def get_queryset(self):
        return Account.objects.filter(user = self.request.user)

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)