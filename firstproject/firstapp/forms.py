from django import forms

from .models import Reservation

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation # define the model want to use
        fields = '__all__' # define the fields we have (all fields)