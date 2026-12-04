from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .models import Account
from .serializers import AccountSerializer


class AccountListCreateView(ListCreateAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer

    def get_queryset(self):
        return Account.objects.filter(user=self.request.user, is_active=True)

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)


class AccountRetrieveView(RetrieveUpdateDestroyAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer

    def get_queryset(self):
        return Account.objects.filter(user=self.request.user)

    def perform_destroy(self, instance):
        if instance.transactions.exists():
            instance.is_active = False
            instance.save()
        else:
            instance.delete()
