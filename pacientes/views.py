from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Paciente
from .serializers import PacienteSerializer


class PacienteViewSet(viewsets.ModelViewSet):
    serializer_class = PacienteSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ['sexo', 'tipo_avc']
    search_fields = ['nome']
    ordering_fields = ['nome', 'idade']

    def get_queryset(self):
        return Paciente.objects.filter(
            responsavel=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(responsavel=self.request.user)