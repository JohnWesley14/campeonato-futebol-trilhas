from django.db import models

class jogador(models.Model):
    POSICOES = [
        ("goleiro", "Goleiro"),
        ("zagueiro", "Zagueiro"),
        ("meia", "Meia"),
        ("atacante", "Atacante"),
    ]
    nome = models.CharField(max_lenght = 100)
    time = models.CharField(max_lenght = 100)
    posicao = models.CharField(max_lenght = 20, choice = POSICOES)
    numero_camisa = models.IntegerField()
    gols = models.IntegerField(default = 0)
    cartoes_amarelos = models.IntegerField(default = 0)
    suspenso = models.BooleanField(default = 0)
    criado_em = models.DateTimeField(auto_now_date = True)

    class Meta:
        ordering = ["nome"]
    def __str__(self):
        return f"{self.nome (self.time)}"