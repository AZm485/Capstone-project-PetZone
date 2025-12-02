from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'bio','email', 'phone', 'address']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input w-full mt-1 p-3 border-2 border-black-600 rounded-md focus:ring-indigo-500 focus:border-indigo-500 bg-white focus:outline-none shadow-sm'}),
            'bio': forms.Textarea(attrs={'class': 'form-textarea w-full mt-1 p-3 border-2 border-gray-300 rounded-md focus:ring-indigo-500 focus:border-indigo-500 bg-white focus:outline-none shadow-sm', 'rows': 4}),
            'email': forms.EmailInput(attrs={'class': 'form-input w-full mt-1 p-3 border-2 border-gray-300 rounded-md focus:ring-indigo-500 focus:border-indigo-500 bg-white focus:outline-none shadow-sm'}),
            'phone': forms.TextInput(attrs={'class': 'form-input w-full mt-1 p-3 border-2 border-gray-300 rounded-md focus:ring-indigo-500 focus:border-indigo-500 bg-white focus:outline-none shadow-sm'}),
            'address': forms.Textarea(attrs={'class': 'form-textarea w-full mt-1 p-3 border-2 border-gray-300 rounded-md focus:ring-indigo-500 focus:border-indigo-500 bg-white focus:outline-none shadow-sm', 'rows': 3}),
        }