from django.urls import path
from .views import GradeListCreateView, GradeUpdateDeleteView, HomeworkListCreateView

urlpatterns = [
    path('grades/', GradeListCreateView.as_view(), name='grades-list-create'),
    path('grades/<int:pk>/', GradeUpdateDeleteView.as_view(), name='grades-update-delete'),
    path('homework/', HomeworkListCreateView.as_view(), name='homework-list-create'),
]
