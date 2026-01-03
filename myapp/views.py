from django.shortcuts import render, redirect, get_object_or_404
from .models import TodoItem
from .forms import TodoForm

def home(request):
    return render(request, "home.html")

def todos(request):
    items = TodoItem.objects.all()

    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect("todos")

    form = TodoForm()
    return render(request, "todos.html", {"todos": items, "form": form})

def toggle_todo(request, todo_id):
    todo = get_object_or_404(TodoItem, id=todo_id)
    todo.completed = not todo.completed
    todo.save()
    return redirect("todos")

def delete_todo(request, todo_id):
    todo = get_object_or_404(TodoItem, id=todo_id)
    todo.delete()
    return redirect("todos")
