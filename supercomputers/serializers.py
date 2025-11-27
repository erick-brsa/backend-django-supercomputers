from rest_framework import serializers

from .models import Supercomputer


class SupercomputerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supercomputer
        fields = '__all__'

