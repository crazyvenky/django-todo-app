from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView
from django.views.generic.edit import CreateView
from django.shortcuts import redirect, get_object_or_404, render
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from django.utils import timezone


from .models import Todo, Profile
from .forms import TodoForm, UpdateEmailForm, ProfileForm

@login_required
def update_email(request):
    user = request.user

    if request.method == "POST":
        form = UpdateEmailForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = UpdateEmailForm(instance=user)

    return render(request, "todo/update_email.html", {"form": form})

@login_required
def profile_view(request):
    user = request.user
    todos = Todo.objects.filter(user=user)

    total = todos.count()
    completed = todos.filter(is_completed=True).count()
    pending = total - completed

    context = {
        "user_obj": user,
        "total": total,
        "completed": completed,
        "pending": pending,
    }

    return render(request, "todo/profile.html", context)


class TodoListView(LoginRequiredMixin, ListView):
    model = Todo
    template_name = 'todo/todo_list.html'
    context_object_name = 'todos'
    ordering = ['-created_at']

    def get_queryset(self):
        user = self.request.user

        # ✅ HARD GUARD — this prevents your crash
        if not user.is_authenticated:
            return Todo.objects.none()

        return Todo.objects.filter(user=user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        todos = context["todos"]

        total = todos.count()
        completed = todos.filter(is_completed=True).count()
        pending = total - completed

        context["form"] = TodoForm()
        context["total"] = total
        context["completed"] = completed
        context["pending"] = pending
        return context



class TodoCreateView(LoginRequiredMixin, CreateView):
    model = Todo
    form_class = TodoForm
    success_url = reverse_lazy('todo_list')

    def form_valid(self, form):
        user = self.request.user
        if not user.is_authenticated:
            return redirect('/accounts/login/')
        form.instance.user = user
        return super().form_valid(form)



def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)

    todo.is_completed = not todo.is_completed

    if todo.is_completed:
        todo.completed_at = timezone.now()
    else:
        todo.completed_at = None

    todo.save()
    return redirect('todo_list')




def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    todo.delete()
    return redirect('todo_list')


@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "todo/edit_profile.html", {"form": form})

def public_profile_view(request, username):
    user = get_object_or_404(User, username=username)
    profile = user.profile

    todos = Todo.objects.filter(user=user)
    total = todos.count()
    completed = todos.filter(is_completed=True).count()

    context = {
        "profile_user": user,
        "profile": profile,
        "total": total,
        "completed": completed,
    }

    return render(request, "todo/public_profile.html", context)
