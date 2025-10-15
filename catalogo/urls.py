from django.urls import path
from .views import FilmeAPIView, AvaliacaoAPIView

urlpatterns = [
    path('filmes/', FilmeAPIView.as_view(), name='filmes'),
    path('avaliacoes/', AvaliacaoAPIView.as_view(), name='avaliacoes'),
]