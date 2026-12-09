from django.db import models

class Time(models.Model):
    nome = models.CharField(max_length = 80, unique = True)
    cidade = models.CharField(max_length = 80)
    fundacao_ano = models.PositiveIntegerField()
    cor_principal = models.CharField(max_length = 20)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Time"
        verbose_name_plural = "Times"

    def __str__(self):
        return self.nome

    
class Jogador(models.Model):
    POSICOES = [
        ("goleiro", "Goleiro"),
        ("zagueiro", "Zagueiro"),
        ("meia", "Meia"),
        ("atacante", "Atacante"),
    ]
    nome = models.CharField(max_length = 100)
    time = models.ForeignKey(Time, on_delete = models.PROTECT, related_name = "jogadores")
    posicao = models.CharField(max_length = 20, choices = POSICOES)
    numero_camisa = models.IntegerField()
    gols = models.IntegerField(default = 0)
    cartoes_amarelos = models.IntegerField(default = 0)
    suspenso = models.BooleanField(default = 0)
    criado_em = models.DateTimeField(auto_now_add = True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Jogador"
        verbose_name_plural = "Jogadores"
    def __str__(self):
        return f"{self.nome} ({self.time})"