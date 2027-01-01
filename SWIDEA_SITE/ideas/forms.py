
from django import forms
from .models import Idea


class IdeaForm(forms.ModelForm):
    class Meta:
        model = Idea
        fields = ['title', 'image', 'content', 'interest', 'devtool']
        labels = {
            'title': '아이디어 제목',
            'image': '아이디어 이미지',
            'content': '아이디어 설명',
            'interest': '관심도',
            'devtool': '활용 개발 도구',
        }
