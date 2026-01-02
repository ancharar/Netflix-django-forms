from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),

    path("titles/", views.title_list, name="title_list"),
    path("titles/add/", views.title_create, name="title_add"),
    path("titles/<int:pk>/edit/", views.title_update, name="title_edit"),
    path("titles/<int:pk>/delete/", views.title_delete, name="title_delete"),
]
