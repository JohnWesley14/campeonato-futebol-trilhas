from django.contrib import admin
from .models import Time, Jogador, Partida, Gol


@admin.register(Time)
class TimeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cidade', 'fundacao_ano', 'cor_principal')
    list_filter = ('cidade', 'cor_principal')
    search_fields = ('nome', 'cidade')


@admin.register(Jogador)
class JogadorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'time', 'posicao', 'numero_camisa', 'gols', 'suspenso')
    list_filter = ('time', 'posicao', 'suspenso')
    search_fields = ('nome', 'time__nome')


@admin.register(Partida)
class PartidaAdmin(admin.ModelAdmin):
    list_display = ('mandante', 'visitante', 'rodada', 'data_hora', 'local', 'status')
    list_filter = ('status', 'rodada', 'mandante', 'visitante')
    search_fields = ('mandante__nome', 'visitante__nome', 'local')


@admin.register(Gol)
class GolAdmin(admin.ModelAdmin):
    list_display = ('jogador', 'partida', 'minuto', 'tipo', 'tempo')
    list_filter = ('tipo', 'tempo')
    search_fields = ('jogador__nome', 'observacao')