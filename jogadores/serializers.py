from rest_framework import serializers
from models import Jogador

class JogadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Jogador
        fields = ["nome", "time", "posicao", "numero_camisa",
                  "gols", "cartoes_amarelos", "suspenso", "criado_em"]
        read_only_fields = ["id", "criado_em"]