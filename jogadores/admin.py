from django.contrib import admin
from .models import Jogador

@admin.register(Jogador)
class JogadorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'time', 'posicao', 'numero_camisa', 'gols', 'suspenso')
    list_filter = ('time', 'posicao', 'suspenso')
    search_fields = ('nome', 'time')