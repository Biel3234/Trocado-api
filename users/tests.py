from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import User


class RegisterUserTests(APITestCase):

    def setUp(self):
        # Roda ANTES de cada teste. Bom para o que todos usam.
        self.url = reverse('register')

    def test_cadastro_valido_cria_usuario(self):
        # Arrange
        dados = {
            'email': 'novo@email.com',
            'password': 'SenhaForte@123',
            'password2': 'SenhaForte@123',
        }

        # Act
        response = self.client.post(self.url, dados, format='json')

        # Assert
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertNotIn('password', response.data)
        self.assertTrue(User.objects.filter(email='novo@email.com').exists())
