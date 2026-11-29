from django.db import models

class Jogador(models.Model):
    POSICOES = [
        ("goleiro", "Goleiro"),
        ("zagueiro", "Zagueiro"),
        ("meia", "Meia"),
        ("atacante", "Atacante"),
    ]
    nome = models.CharField(max_length = 100)
    time = models.CharField(max_length = 100)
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