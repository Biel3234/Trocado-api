from django.urls import path
from .views import RegisterUserView, MeUserView

urlpatterns = [
    path('register/', RegisterUserView.as_view(), name='register'),
    path('me/', MeUserView.as_view(), name='meuser'),
]
