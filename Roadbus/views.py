from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from django.contrib.auth.models import User, auth
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import *


# Create your views here.
def register(request):
    if request.method == 'POST':
        username = request.POST['username']   
        email = request.POST['email']
        password = request.POST['password']
        confirmpassword = request.POST['confirmpassword']

        if password != confirmpassword:
            error_message = ('Passwords do not match.')
            return HttpResponse(error_message)
            
        data = User.objects.create_user(username = username, email = email, password = password)
        data.save()
        return HttpResponseRedirect(reverse("login"))
    return render(request, "Roadbus/register.html")

def login(request):
    if  request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username = username, password = password)
        if user is not None:
            auth.login(request,user)
            return HttpResponseRedirect(reverse("home"))
            
    return render(request, 'Roadbus/login.html')

@login_required
def home(request):
    return render(request, "Roadbus/home.html")

@login_required
def search(request):
    if request.method == "POST":
             origin = request.POST['origin']
             destination = request.POST['destination']  
             buses = Bus.objects.filter(origin=origin, destination=destination)
             return render(request,"Roadbus/available.html",{ "buses" : buses})
    return render(request, "Roadbus/search.html")

@login_required
def reservation(request):
    if request.method == "POST":
        username = request.POST['username']   
        email = request.POST['email']
        origin = request.POST['origin']
        destination = request.POST['destination'] 
        date = request.POST['date']
        booking = Booking(username = username, email = email, origin =  origin, destination= destination, date = date)
        booking.save()
        return HttpResponseRedirect(reverse("seebookings"))
    
    return render(request, 'Roadbus/reservation.html')

@login_required
def seebookings(request):
     bookings = Booking.objects.filter(username=request.user.username)
     return render(request, "Roadbus/seebookings.html",{ 'bookings' : bookings })
     
@login_required
def feedback(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        feedback_text = request.POST.get('feedback')

        message = Feedback(username=username, email=email, feedback=feedback_text)
        message.save()
        return HttpResponseRedirect(reverse("home"))

    return render(request, 'Roadbus/feedback.html')

def logout_view(request):
    logout(request)
    return redirect('login') 
   