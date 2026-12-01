from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action, api_view
from .models import Jogador
from .serializers import JogadorSerializer
from django.db.models import Avg, Count

class JogadoresViewSet(viewsets.ModelViewSet):

    queryset = Jogador.objects.all()
    serializer_class = JogadorSerializer

    def get_queryset(self):
        qs = Jogador.objects.all()

        nome = self.request.query_params.get("nome")
        if nome:
            qs = qs.filter(nome__icontains=nome)

        time = self.request.query_params.get("time")
        if time:
            qs = qs.filter(time__icontains=time)

        gols = self.request.query_params.get("gols")
        if gols:
            qs = qs.filter(gols__gte=gols)

        return qs