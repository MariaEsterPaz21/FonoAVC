from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Avaliacao, Evolucao
from .serializers import (
    AvaliacaoSerializer,
    EvolucaoSerializer
)


class AvaliacaoViewSet(viewsets.ModelViewSet):
    serializer_class = AvaliacaoSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ['paciente', 'data']

    def get_queryset(self):
        return Avaliacao.objects.filter(
            paciente__responsavel=self.request.user
        )


class EvolucaoViewSet(viewsets.ModelViewSet):
    serializer_class = EvolucaoSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ['paciente', 'data']

    def get_queryset(self):
        return Evolucao.objects.filter(
            paciente__responsavel=self.request.user
        )