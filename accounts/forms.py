from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class SignUpForm(UserCreationForm):
    required_fields = ('email', 'first_name', 'last_name', 'phone_number', 'address')

    class Meta:
        model = User
        fields = (
            'username',
            'email',
            'first_name',
            'last_name',
            'role',
            'phone_number',
            'address',
            'date_of_birth',
            'profile_photo',
            'password1',
            'password2',
        )
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.required_fields:
            self.fields[field_name].required = True

    def clean_employee_id(self):
        employee_id = self.cleaned_data.get('employee_id')
        role = self.cleaned_data.get('role')
        if role in {User.Role.ADMIN, User.Role.MANAGER, User.Role.STAFF} and not employee_id:
            raise forms.ValidationError('Employee ID is required for internal roles.')
        return employee_id or None


class UserUpdateForm(forms.ModelForm):
    required_fields = ('first_name', 'last_name', 'email', 'phone_number', 'address')

    class Meta:
        model = User
        fields = (
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'department',
            'employee_id',
            'address',
            'date_of_birth',
            'profile_photo',
        )
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.required_fields:
            self.fields[field_name].required = True

    def clean_employee_id(self):
        employee_id = self.cleaned_data.get('employee_id')
        return employee_id or None
