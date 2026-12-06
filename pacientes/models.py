from django.db import models
from django.contrib.auth.models import User


class Paciente(models.Model):
    nome = models.CharField(max_length=150)
    idade = models.PositiveIntegerField()
    sexo = models.CharField(max_length=20)
    data_avc = models.DateField()
    tipo_avc = models.CharField(max_length=50)
    responsavel = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.nome