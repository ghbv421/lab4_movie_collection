from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Movie

class MovieTests(APITestCase):
    def test_create_movie_v1(self):

        url = reverse('movie-list', kwargs={'version': 'v1'})
        data = {'title': 'The Matrix', 'year': 1999, 'rating': 8.7}
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)