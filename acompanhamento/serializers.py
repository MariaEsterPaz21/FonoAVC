
from rest_framework import serializers
from .models import Avaliacao, Evolucao


class AvaliacaoSerializer(serializers.ModelSerializer):

    def validate_paciente(self, paciente):
        request = self.context.get('request')

        if request is None or paciente.responsavel != request.user:
            raise serializers.ValidationError(
                "Você não tem permissão para acessar este paciente."
            )

        return paciente

    class Meta:
        model = Avaliacao
        fields = '__all__'


class EvolucaoSerializer(serializers.ModelSerializer):

    def validate_paciente(self, paciente):
        request = self.context.get('request')

        if request is None or paciente.responsavel != request.user:
            raise serializers.ValidationError(
                "Você não tem permissão para acessar este paciente."
            )

        return paciente

    class Meta:
        model = Evolucao
        fields = '__all__'
