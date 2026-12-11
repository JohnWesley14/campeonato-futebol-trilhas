from django.http import Http404
from django.db.models.deletion import ProtectedError
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action, api_view
from .models import Gol, Jogador, Partida, Time
from .serializers import GolSerializer, JogadorSerializer, PartidaSerializer, TimeSerializer
from django.db.models import Avg, Count


class ProtectedDeleteModelViewSet(viewsets.ModelViewSet):
    def destroy(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
        except Http404:
            return Response(
                {"detail": "O registro solicitado não existe."},
                status=400,
            )

        try:
            self.perform_destroy(instance)
        except ProtectedError:
            return Response(
                {"detail": "Não é possível excluir este registro porque existem registros relacionados."},
                status=409,
            )

        return Response(status=204)


class TimesViewSet(ProtectedDeleteModelViewSet):
    queryset = Time.objects.all()
    serializer_class = TimeSerializer


class JogadoresViewSet(ProtectedDeleteModelViewSet):

    queryset = Jogador.objects.all()
    serializer_class = JogadorSerializer

    def get_queryset(self):
        qs = Jogador.objects.all()

        nome = self.request.query_params.get("nome")
        if nome:
            qs = qs.filter(nome__icontains=nome)

        time = self.request.query_params.get("time")
        if time:
            qs = qs.filter(time_id=time)

        gols = self.request.query_params.get("gols")
        if gols:
            qs = qs.filter(gols=gols)

        posicao = self.request.query_params.get("posicao")
        if posicao:
            qs = qs.filter(posicao__iexact=posicao)

        return qs

    @action(detail=True, methods=['post'])
    def cartao_amarelo(self, request, pk=None):
        jogador = self.get_object()

        if jogador.suspenso:
            return Response({'error': 'O jogador está suspenso e não pode receber mais cartões amarelos.'}, status=400)

        jogador.cartoes_amarelos += 1
        jogador.save()

        if jogador.cartoes_amarelos >= 3:
            jogador.suspenso = True
            jogador.save()
            return Response({'message': 'O jogador recebeu 3 cartões amarelos e está suspenso.'}, status=400)
        
        return Response({'cartoes_amarelos': jogador.cartoes_amarelos})


class PartidasViewSet(viewsets.ModelViewSet):
    queryset = Partida.objects.all()
    serializer_class = PartidaSerializer


class GolsViewSet(viewsets.ModelViewSet):
    queryset = Gol.objects.all()
    serializer_class = GolSerializer


@api_view(['GET'])
def resumo_jogadores(request):
    qs = Jogador.objects.all()
    total = qs.count()

    return Response({
        'total':          total,
        'media_gols':     qs.aggregate(Avg('gols'))['gols__avg'],
        'total_gols':     qs.aggregate(Count('gols'))['gols__count'],
        'por_posicao':    list(qs.values('posicao').annotate(qtd=Count('id'))),
    })