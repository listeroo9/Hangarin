import random
from datetime import datetime, timedelta
from tasks.models import Task, Priority, Category

titles = [
    "Finish homework",
    "Study Django",
    "Clean room",
    "Work on project"
]

def run():
    for i in range(100):
        Task.objects.create(
            title=random.choice(titles) + f" #{i+1}",
            priority=random.choice(Priority.objects.all()),
            category=random.choice(Category.objects.all()),
            deadline=datetime.now() + timedelta(days=random.randint(1, 30))
        )