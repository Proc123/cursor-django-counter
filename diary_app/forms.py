from django import forms
from .models import Diary


class DiaryForm(forms.ModelForm):
    class Meta:
        model = Diary
        fields = ['title', 'category', 'entry_date', 'wake_up_time', 'bed_time', 'content', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'タイトルを入力してください'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'entry_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'wake_up_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'bed_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': '本文を入力してください'
            }),
            'tags': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'タグをカンマ区切りで入力（例: 会議, プロジェクト）'
            }),
        }
        labels = {
            'title': 'タイトル',
            'category': 'カテゴリ',
            'entry_date': '日付',
            'wake_up_time': '起床時刻',
            'bed_time': '就寝時刻',
            'content': '本文',
            'tags': 'タグ',
        }


