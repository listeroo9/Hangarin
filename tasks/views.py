from django.shortcuts import render
from .models import Task, Category, Priority, Note

def home(request):
    status_filter = request.GET.get('status')
    priority_filter = request.GET.get('priority')

    tasks = Task.objects.all()

    if status_filter:
        tasks = tasks.filter(status=status_filter)

    if priority_filter:
        tasks = tasks.filter(priority__name=priority_filter)

    return render(request, 'tasks/home.html', {
        'tasks': tasks,
        'status_filter': status_filter,
        'priority_filter': priority_filter
    })
def tasks_view(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/tasks.html', {'tasks': tasks})

def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'tasks/categories.html', {'categories': categories})

def priorities_view(request):
    priorities = Priority.objects.all()
    return render(request, 'tasks/priorities.html', {'priorities': priorities})

def notes_view(request):
    notes = Note.objects.all()
    return render(request, 'tasks/notes.html', {'notes': notes})