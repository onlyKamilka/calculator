from rest_framework import serializers
from .models import History


class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = ['id', 'user', 'number1', 'number2', 'operation', 'result', 'timestamp']
        read_only_fields = ['id', 'user', 'result', 'timestamp']
