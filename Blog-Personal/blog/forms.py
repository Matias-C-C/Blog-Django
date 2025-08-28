from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'email', 'website', 'content']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tu nombre'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tu email'
            }),
            'website': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tu sitio web (opcional)'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Escribe tu comentario...'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['website'].required = False
        self.fields['name'].widget.attrs.update({'required': True})
        self.fields['email'].widget.attrs.update({'required': True})
        self.fields['content'].widget.attrs.update({'required': True})