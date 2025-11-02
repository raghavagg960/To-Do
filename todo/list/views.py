from django.shortcuts import get_object_or_404, render, HttpResponse, redirect
from .forms import Registration, TaskForm
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from .models import Task

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('home')
    else:
        form = TaskForm()

    return render(request, 'index.html', {'form': form, 'tasks': tasks})

    # Show all tasks for the logged-in user
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')

    return render(request, "index.html", {"form": form, "tasks": tasks})
    
@login_required
def toggle_task(request, task_id):
    """Toggle completion status of a task"""
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('home')

def register(request):
    print("before POST check")
    if request.method == "POST":
        print("after POST check")
        form = Registration(request.POST)
        print("before valid check")
        if form.is_valid():
            print("after valid check")
            form.save()
            return redirect("login")
        else:
            print("form errors:", form.errors)

    form = Registration()
    return render(request, "register.html", {"form": form})
    


def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            auth_login(request, user)
            return redirect("home")
        else:
            return HttpResponse("Invalid credentials")

    return render(request, "login.html")

@login_required
def logout_view(request):
    auth_logout(request)
    return redirect("login")

def delete(request, id):
    return HttpResponse("delete")
