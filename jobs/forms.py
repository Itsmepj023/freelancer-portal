from django import forms
from .models import Job, Application


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'requirements', 'budget', 'location', 'category']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'requirements': forms.Textarea(attrs={'rows': 3}),
        }


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cover_letter', 'proposed_rate']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 5, 
                                                'placeholder': 'Tell us why you are perfect for this job...'}),
        }


class JobSearchForm(forms.Form):
    search = forms.CharField(max_length=200, required=False, 
                           widget=forms.TextInput(attrs={'placeholder': 'Search jobs...'}))
    category = forms.CharField(max_length=100, required=False)
    location = forms.CharField(max_length=200, required=False)
    min_budget = forms.DecimalField(min_value=0, required=False)
    max_budget = forms.DecimalField(min_value=0, required=False)