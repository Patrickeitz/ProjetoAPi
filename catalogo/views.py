from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Filme, Avaliacao
from .serializers import FilmeSerializer, AvaliacaoSerializer


class FilmeAPIView(APIView):
    """
    API de avaliação de filmes
    """
    def get(self, request):
        filmes = Filme.objects.all()
        serializer = FilmeSerializer(filmes, many=True)
        return Response(serializer.data)
    


class AvaliacaoAPIView(APIView):
    """
    API de avaliação de filmes
    """
    def get(self, request):
        avaliacoes = Avaliacao.objects.all()
        serializer = AvaliacaoSerializer(avaliacoes, many=True)
        return Response(serializer.data)