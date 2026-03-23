from django.contrib import admin
from django.urls import path
from tasks import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tasks/', views.tasks_view, name='tasks'),
    path('categories/', views.categories_view, name='categories'),
    path('priorities/', views.priorities_view, name='priorities'),
    path('notes/', views.notes_view, name='notes'),
    path('admin/', admin.site.urls),
]