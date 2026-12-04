from django.urls import path

from .views import AccountListCreateView, AccountRetrieveView

urlpatterns = [
    path('accounts/', AccountListCreateView.as_view(), name='account'),
    path('accounts/<int:pk>/', AccountRetrieveView.as_view(), name='account_detail'),
]
