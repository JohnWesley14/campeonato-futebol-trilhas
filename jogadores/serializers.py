from rest_framework import serializers
from .models import Gol, Jogador, Partida, Time


class TimeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Time
        fields = ["id", "nome", "cidade", "fundacao_ano", "cor_principal"]
        read_only_fields = ["id"]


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


class PartidaSerializer(serializers.ModelSerializer):
    mandante = serializers.PrimaryKeyRelatedField(
        queryset=Time.objects.all(),
        error_messages={
            "does_not_exist": "O time mandante informado não existe.",
            "incorrect_type": "Informe um ID válido para o time mandante.",
        },
    )
    visitante = serializers.PrimaryKeyRelatedField(
        queryset=Time.objects.all(),
        error_messages={
            "does_not_exist": "O time visitante informado não existe.",
            "incorrect_type": "Informe um ID válido para o time visitante.",
        },
    )

    class Meta:
        model = Partida
        fields = [
            "id",
            "data_hora",
            "local",
            "rodada",
            "status",
            "mandante",
            "visitante",
        ]
        read_only_fields = ["id"]


class GolSerializer(serializers.ModelSerializer):
    jogador = serializers.PrimaryKeyRelatedField(
        queryset=Jogador.objects.all(),
        error_messages={
            "does_not_exist": "O jogador informado não existe.",
            "incorrect_type": "Informe um ID válido para o jogador.",
        },
    )
    partida = serializers.PrimaryKeyRelatedField(
        queryset=Partida.objects.all(),
        error_messages={
            "does_not_exist": "A partida informada não existe.",
            "incorrect_type": "Informe um ID válido para a partida.",
        },
    )

    class Meta:
        model = Gol
        fields = [
            "id",
            "minuto",
            "tipo",
            "tempo",
            "observacao",
            "jogador",
            "partida",
        ]
        read_only_fields = ["id"]