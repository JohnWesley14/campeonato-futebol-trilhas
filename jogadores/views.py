from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action, api_view
from .models import Jogador
from .serializers import JogadorSerializer
from django.db.models import Avg, Count

class JogadoresViewSet(viewsets.ModelViewSet):

    queryset = Jogador.objects.all()
    serializer_class = JogadorSerializer

    