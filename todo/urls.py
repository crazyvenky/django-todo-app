from django.urls import path
from . import views

urlpatterns = [
    path('', views.TodoListView.as_view(), name = 'todo_list'),
    path('add/',views.TodoCreateView.as_view(), name='todo_add'),
    path('complete/<int:todo_id>/',views.complete_todo, name="complete_todo"),
    path('delete/<int:todo_id>/', views.delete_todo, name="delete_todo"),
    path('profile/', views.profile_view, name='profile'),
    path("update-email/", views.update_email, name="update_email"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),
    path("u/<str:username>/", views.public_profile_view, name="public_profile"),


]
