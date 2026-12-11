from rest_framework import serializers
from .models import Jogador, Time

class JogadorSerializer(serializers.ModelSerializer):
    time = serializers.PrimaryKeyRelatedField(
        queryset=Time.objects.all(),
        error_messages={
            "does_not_exist": "O time informado não existe.",
            "incorrect_type": "Informe um ID de time válido.",
        },
    )

    class Meta:
        model = Jogador
        fields = ["id", "nome", "time", "posicao", "numero_camisa", "gols", "cartoes_amarelos", "suspenso", "criado_em"]
        read_only_fields = ["id", "criado_em"]

    def validate_nome(self, value):
        nome = value.strip()
        if len(nome) < 2:
            raise serializers.ValidationError("O nome do jogador deve ter pelo menos 2 caracteres.")
        return nome

    def validate_numero_camisa(self, value):
        if value < 1 or value > 99:
            raise serializers.ValidationError("O número da camisa deve estar entre 1 e 99.")
        return value

    def validate_gols(self, value):
        if value < 0:
            raise serializers.ValidationError("O número de gols não pode ser negativo.")
        return value