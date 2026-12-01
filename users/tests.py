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

    def test_senhas_diferentes_retorna_400(self):
        # Arrange
        dados = {
            'email': 'novo@email.com',
            'password': 'SenhaForte@123',
            'password2': 'OutraSenha@456',
        }

        # Act
        response = self.client.post(self.url, dados, format='json')

        # Assert
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password', response.data)
        self.assertFalse(User.objects.exists())

    def test_email_duplicado_com_maiusculas_retorna_400(self):
        # Arrange
        User.objects.create_user(email='existente@email.com', password='SenhaForte@123')
        dados = {
            'email': 'EXISTENTE@Email.com',
            'password': 'SenhaForte@123',
            'password2': 'SenhaForte@123',
        }

        # Act
        response = self.client.post(self.url, dados, format='json')

        # Assert: 400 e não 500 (IntegrityError)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)
        self.assertEqual(User.objects.count(), 1)

    def test_senha_fraca_retorna_400(self):
        # Arrange
        dados = {
            'email': 'novo@email.com',
            'password': '123',
            'password2': '123',
        }

        # Act
        response = self.client.post(self.url, dados, format='json')

        # Assert
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password', response.data)
        self.assertFalse(User.objects.exists())

    def test_email_salvo_em_minusculas(self):
        # Arrange
        dados = {
            'email': 'Novo@EMAIL.com',
            'password': 'SenhaForte@123',
            'password2': 'SenhaForte@123',
        }

        # Act
        response = self.client.post(self.url, dados, format='json')

        # Assert
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.get().email, 'novo@email.com')


class LoginTests(APITestCase):

    def setUp(self):
        self.url = reverse('token_obtain_pair')
        User.objects.create_user(email='eu@email.com', password='SenhaForte@123')

    def test_login_valido_retorna_tokens(self):
        # Act
        response = self.client.post(
            self.url,
            {'email': 'eu@email.com', 'password': 'SenhaForte@123'},
            format='json',
        )

        # Assert
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_senha_errada_retorna_401(self):
        # Act
        response = self.client.post(
            self.url,
            {'email': 'eu@email.com', 'password': 'SenhaErrada@999'},
            format='json',
        )

        # Assert
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertNotIn('access', response.data)

class GetUserTests(APITestCase):

    def setUp(self):
        self.url = reverse('meuser')
        self.user = User.objects.create_user(
            email='eu@email.com', password='SenhaForte@123'
        )

    def test_usuario_autenticado_ve_seus_dados(self):
        # Arrange
        self.client.force_authenticate(user=self.user)

        # Act
        response = self.client.get(self.url)

        # Assert
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {'email': 'eu@email.com'})

    def test_sem_autenticacao_retorna_401(self):
        # Act
        response = self.client.get(self.url)

        # Assert
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_retorna_apenas_o_usuario_logado(self):
        # Arrange
        User.objects.create_user(email='outro@email.com', password='SenhaForte@123')
        self.client.force_authenticate(user=self.user)

        # Act
        response = self.client.get(self.url)

        # Assert
        self.assertEqual(response.data['email'], 'eu@email.com')

    def test_acesso_com_token_jwt(self):
        # Arrange: faz login de verdade pelo endpoint de token
        login = self.client.post(
            reverse('token_obtain_pair'),
            {'email': 'eu@email.com', 'password': 'SenhaForte@123'},
            format='json',
        )
        token = login.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

        # Act
        response = self.client.get(self.url)

        # Assert
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['email'], 'eu@email.com')

    def test_token_invalido_retorna_401(self):
        # Arrange
        self.client.credentials(HTTP_AUTHORIZATION='Bearer token-falso')

        # Act
        response = self.client.get(self.url)

        # Assert
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

