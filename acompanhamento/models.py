from django.db import models
from pacientes.models import Paciente


class Avaliacao(models.Model):
    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.CASCADE,
        related_name='avaliacoes'
    )

    data = models.DateField()
    fala = models.TextField()
    linguagem = models.TextField()
    degluticao = models.TextField()
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return f"Avaliação de {self.paciente.nome}"


class Evolucao(models.Model):
    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.CASCADE,
        related_name='evolucoes'
    )

    data = models.DateField()
    descricao = models.TextField()
    objetivos = models.TextField(blank=True)

    def __str__(self):
        return f"Evolução de {self.paciente.nome}"