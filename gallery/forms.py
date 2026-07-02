from django import forms
from django.contrib.auth.models import User

from .models import Profile, Post


class ProfileForm(forms.ModelForm):

    class Meta:

        model = Profile

        fields = [
            'display_name',
            'avatar',
            'bio',
            'is_private'
        ]

        widgets = {
            'bio': forms.Textarea(
                attrs={'rows': 3}
            )
        }


class UserForm(forms.ModelForm):

    class Meta:

        model = User

        fields = [
            'username'
        ]


class PostForm(forms.ModelForm):

    class Meta:

        model = Post

        fields = [
            'title',
            'caption',
            'tags',
            'post_type',
            'image',
            'video',
            'audio',
            'album_cover'
        ]

        widgets = {

            'caption': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Write a caption...'
                }
            ),

            'tags': forms.TextInput(
                attrs={
                    'placeholder': '#music #cat #art'
                }
            ),

        }

