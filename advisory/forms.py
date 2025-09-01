from django import forms
from .models import FarmInput

class FarmInputForm(forms.ModelForm):
    class Meta:
        model = FarmInput
        fields = '__all__'
        exclude = ['created_at']
        
        widgets = {
            'district': forms.Select(attrs={'class': 'form-select'}),
            'crop': forms.Select(attrs={'class': 'form-select'}),
            'season': forms.Select(attrs={'class': 'form-select'}),
            'sowing_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'field_area': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}),
            'irrigation': forms.Select(attrs={'class': 'form-select'}),
            'soil_type': forms.Select(attrs={'class': 'form-select'}),
            'soil_health_card': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'seed_variety': forms.Select(attrs={'class': 'form-select'}),
            'pest_presence': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        
        labels = {
            'district': 'District',
            'crop': 'Crop Type',
            'season': 'Growing Season',
            'sowing_date': 'Sowing Date',
            'field_area': 'Field Area (hectares)',
            'irrigation': 'Irrigation Type',
            'soil_type': 'Soil Type',
            'soil_health_card': 'Soil Health Card Available?',
            'seed_variety': 'Seed Variety',
            'pest_presence': 'Pest/Disease Present?',
        }