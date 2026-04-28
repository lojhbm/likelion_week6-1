from django import forms
from .models import SetLog

class SetLogForm(forms.ModelForm):
    class Meta:
        model = SetLog
        fields = ['content', 'photo']  # 입력받을 필드를 정의