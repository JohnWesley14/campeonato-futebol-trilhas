from django.db import models

class Time(models.Model):
    nome = models.CharField(max_length = 80, unique = True)
    cidade = models.CharField(max_length = 80)
    fundacao_ano = models.PositiveIntegerField(verbose_name = "Ano de fundação")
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
    posicao = models.CharField(max_length = 20, choices = POSICOES, verbose_name = "Posição")
    numero_camisa = models.IntegerField(verbose_name = "Número da camisa")
    gols = models.IntegerField(default = 0)
    cartoes_amarelos = models.IntegerField(default = 0, verbose_name = "Cartões amarelos")
    suspenso = models.BooleanField(default = 0)
    criado_em = models.DateTimeField(auto_now_add = True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Jogador"
        verbose_name_plural = "Jogadores"
    def __str__(self):
        return f"{self.nome} ({self.time})"

class Partida(models.Model):
    STATUS = [
        ("agendada", "Agendada"),
        ("finalizada", "Finalizada"),
    ]
    data_hora = models.DateTimeField(verbose_name = "Data e hora")
    local = models.CharField(max_length = 100)
    rodada = models.PositiveIntegerField()
    status = models.CharField(max_length = 20, choices = STATUS, default = "agendada")
    mandante = models.ForeignKey(Time, on_delete = models.PROTECT, related_name = "partidas_mandante")
    visitante = models.ForeignKey(Time, on_delete = models.PROTECT, related_name = "partidas_visitante")

    class Meta:
        ordering = ["-data_hora"]
        verbose_name = "Partida"
        verbose_name_plural = "Partidas"
        constraints = [
            models.UniqueConstraint(
                fields = ["mandante", "visitante", "rodada"],
                name = "partida_unica_por_rodada",
            ),
        ]

    def __str__(self):
        return f"{self.mandante} x {self.visitante} (rodada {self.rodada})"


class Gol(models.Model):
    TIPOS = [
        ("normal", "Normal"),
        ("penalti", "Penalti"),
        ("falta", "Falta"),
        ("contra", "Contra"),
    ]
    TEMPOS = [
        ("primeiro", "Primeiro tempo"),
        ("segundo", "Segundo tempo"),
    ]
    minuto = models.PositiveIntegerField()
    tipo = models.CharField(max_length = 20, choices = TIPOS)
    tempo = models.CharField(max_length = 20, choices = TEMPOS)
    observacao = models.CharField(max_length = 150, blank = True, verbose_name = "Observação")
    jogador = models.ForeignKey(Jogador, on_delete = models.PROTECT, related_name = "gols_marcados")
    partida = models.ForeignKey(Partida, on_delete = models.CASCADE, related_name = "gols")

    class Meta:
        ordering = ["partida", "minuto"]
        verbose_name = "Gol"
        verbose_name_plural = "Gols"

    def __str__(self):
        return f"{self.jogador} aos {self.minuto} min ({self.partida})"