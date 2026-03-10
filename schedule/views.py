from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Schedule
from .serializers import ScheduleSerializer


class ScheduleListView(generics.ListAPIView):
    queryset = Schedule.objects.select_related('school_class', 'subject').all()
    serializer_class = ScheduleSerializer
    permission_classes = [IsAuthenticated]
