from django.urls import path
from . import views

urlpatterns = [
    path("my-api/", views.my_api, name="my-api"),
    path("get_task/", views.get_task, name="get_task"),
    path("add_tasks/", views.add_tasks, name="add_tasks")
]