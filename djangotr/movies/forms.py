from django import forms
from .models import Task, TaskImage, TaskComment


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "status", "priority", "deadline"]
        labels = {
            "title": "Назва",
            "description": "Опис",
            "status": "Статус",
            "priority": "Пріоритет",
            "deadline": "Термін виконання",
        }

        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "status": forms.Select(attrs={"class": "form-control"}),
            "priority": forms.Select(attrs={"class": "form-control"}),
            "deadline": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }


class TaskImageForm(forms.ModelForm):
    class Meta:
        model = TaskImage
        fields = ["image1", "image2"]
        labels = {
            "image1": "зображення 1",
            "image2": "зображення 2",
            
        }
        widgets = {
            "image1": forms.ClearableFileInput(attrs={"class": "form-control", "accept": "image/*"}),
            "image2": forms.ClearableFileInput(attrs={"class": "form-control", "accept": "image/*"}),
        }
class TaskCommentForm(forms.ModelForm):
    class Meta:
        model = TaskComment
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={"class": "form-control", "rows": 2})
        }
