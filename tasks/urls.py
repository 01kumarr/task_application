from django.urls import path, include
from .views import TaskViewSet
from rest_framework.routers import DefaultRouter

routers = DefaultRouter()
routers.register(r"tasks", TaskViewSet, basename="task")

urlpatterns = [
    path("api/", include(routers.urls))
]