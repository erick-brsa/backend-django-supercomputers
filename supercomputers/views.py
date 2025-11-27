from rest_framework import viewsets

from .models import Supercomputer
from .serializers import SupercomputerSerializer


class SupercomputerViewSet(viewsets.ModelViewSet):
    """ViewSet que expone todas las operaciones CRUD."""

    queryset = Supercomputer.objects.all().order_by('name')
    serializer_class = SupercomputerSerializer
