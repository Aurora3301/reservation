from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from .forms import ReservationForm
def hello_world(request):
    return HttpResponse("Hello, World!")

class HelloHongKong(View):
    def get(self, request):
        return HttpResponse("Hello, Hong Kong!")
    
def home(request):
    form = ReservationForm()
    
    if request.method == 'POST':
        form = ReservationForm(request.POST) # populate the form with data from the request
        if form.is_valid():
            form.save() # save the form data to the database
            return HttpResponse("success")

    return render(request, 'index.html', {'form': form})