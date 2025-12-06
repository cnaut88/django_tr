from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.http import HttpResponseForbidden
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Task, TaskImage, TaskComment
from .forms import TaskForm, TaskImageForm, TaskCommentForm


class TaskListView(ListView):
    model = Task
    template_name = "task_list.html"
    context_object_name = "tasks"

    def get_queryset(self):
        qs = Task.objects.all()

        status = self.request.GET.get("status")
        priority = self.request.GET.get("priority")
        deadline = self.request.GET.get("deadline")

        if status:
            qs = qs.filter(status=status)

        if priority:
            qs = qs.filter(priority=priority)

        if deadline:
            qs = qs.filter(deadline__lte=deadline)

        return qs



class TaskDetailView(DetailView):
    model = Task
    template_name = "task_detail.html"
    context_object_name = "task"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comment_form"] = TaskCommentForm()
        return context

    def post(self, request, *args, **kwargs):
        task = self.get_object()
        form = TaskCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.task = task
            comment.author = request.user
            comment.save()
        return redirect("task_detail", pk=task.pk)




class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = "task_form.html"
    success_url = reverse_lazy("task_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["image_form"] = TaskImageForm()
        return context

    def form_valid(self, form):
        form.instance.author = self.request.user
        response = super().form_valid(form)

        image_form = TaskImageForm(self.request.POST, self.request.FILES)
        if image_form.is_valid():
            images = image_form.save(commit=False)
            images.task = self.object
            images.save()

        return response


class TaskUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "task_form.html"

    def test_func(self):
        return self.get_object().author == self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["image_form"] = TaskImageForm()
        context["form_title"] = "Редагування завдання"
        return context

    def form_valid(self, form):
        response = super().form_valid(form)
        image_form = TaskImageForm(self.request.POST, self.request.FILES)

        if image_form.is_valid():
            images = image_form.save(commit=False)
            images.task = self.object
            images.save()

        return response
    def dispatch(self, request, *args, **kwargs):
        task = self.get_object()
        if task.author != request.user:
            return HttpResponseForbidden("У вас немає прав на редагування цього завдання.")
        return super().dispatch(request, *args, **kwargs)


    def get_success_url(self):
        return reverse_lazy("task_detail", kwargs={"pk": self.object.pk})


class TaskDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Task
    template_name = "task_delete.html"
    success_url = reverse_lazy("task_list")

    def test_func(self):
        task = self.get_object()
        return task.author == self.request.user

    def dispatch(self, request, *args, **kwargs):
        task = self.get_object()
        if task.author != request.user:
            return HttpResponseForbidden("У вас немає прав на редагування цього завдання.")
        return super().dispatch(request, *args, **kwargs)


