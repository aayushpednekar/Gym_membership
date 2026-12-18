from django import forms
from .models import Gym


class MemberForm(forms.ModelForm):
    age = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
    )

    class Meta:
        model = Gym
        fields = ['name', 'age', 'city', 'email', 'phone', 'membership_type', 'joined_on']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'autocomplete': 'name'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'autocomplete': 'address-level2'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'autocomplete': 'email'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'autocomplete': 'tel'}),
            'membership_type': forms.Select(attrs={'class': 'form-select'}),
            'joined_on': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'},
                format='%Y-%m-%d',
            ),
        }
        labels = {
            'joined_on': 'Membership start date',
            'membership_type': 'Membership plan',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['joined_on'].input_formats = ['%Y-%m-%d']
        for field in self.fields.values():
            field.help_text = ''
