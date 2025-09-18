from django.contrib import messages, auth
from django.contrib.auth import authenticate, login as auth_login
from django.http import HttpResponse, JsonResponse, HttpResponseNotAllowed
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.conf import settings
from django.db.models import Q
import stripe
import json
import logging
from allauth.socialaccount.models import SocialAccount
from allauth.account.forms import LoginForm, SignupForm, ResetPasswordForm
from .models import Car, ECar, TestDrive, Wallet, Transaction, ChargingStation, ChargeStation
from .forms import TestDriveForm, CarSearchForm, CustomUserCreationForm, CustomAuthenticationForm

logger = logging.getLogger(__name__)

# Add Funds to Wallet
def add_funds(request):
    return render(request, 'add_funds.html', {
        'STRIPE_TEST_PUBLIC_KEY': settings.STRIPE_TEST_PUBLIC_KEY
    })

@csrf_exempt
def create_charge(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        token = data.get('token')
        amount = float(data.get('amount'))

        if not token or amount <= 0:
            return JsonResponse({'success': False, 'error': 'Invalid token or amount'})

        try:
            charge = stripe.Charge.create(
                amount=int(amount * 100),
                currency='usd',
                source=token,
                description='Add funds to wallet',
            )
            wallet, created = Wallet.objects.get_or_create(user=request.user)
            wallet.add_funds(amount, 'Added funds via Stripe')
            return JsonResponse({'success': True})
        except stripe.error.CardError as e:
            return JsonResponse({'success': False, 'error': str(e)})
        except Wallet.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Wallet not found'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': 'An error occurred: ' + str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def transaction_view(request):
    return render(request, 'transaction.html')

def wallet(request):
    wallet = Wallet.objects.get_or_create(user=request.user)
    return render(request, 'wallet.html', {'wallet': wallet})

def home(request):
    return render(request, 'home.html')

def register(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save(request)
            messages.success(request, "Registration successful! You are now logged in.")
            return redirect("home")
    else:
        form = SignupForm()
    return render(request, "register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(request, username=form.cleaned_data['login'], password=form.cleaned_data['password'])
            if user:
                auth_login(request, user)
                messages.success(request, "Login successful!")
                return redirect("home")
            else:
                messages.error(request, "Invalid username or password!")
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})

def logout_view(request):
    auth.logout(request)
    return redirect('/')

def compare_cars(request):
    if request.method == 'POST':
        car_ids = request.POST.getlist('compare_car')
        cars_to_compare = ECar.objects.filter(id__in=car_ids)
        return render(request, 'profile.html', {'cars_to_compare': cars_to_compare})
    cars = ECar.objects.all()
    return render(request, 'compare_cars.html', {'cars': cars})

def brand(request):
    brands = ECar.objects.values('make', 'photo').distinct()
    return render(request, 'brand.html', {'brands': brands})

def car_list(request, make):
    cars = ECar.objects.filter(make=make)
    return render(request, 'car_list.html', {'make': make, 'cars': cars})

def car(request, car_id):
    car = get_object_or_404(ECar, id=car_id)
    return render(request, 'car.html', {'car': car})

def car_search(request):
    query = request.GET.get('query', '')
    cars = ECar.objects.filter(Q(make__icontains=query) | Q(model__icontains=query)) if query else ECar.objects.all()
    return render(request, 'car_search.html', {'cars': cars, 'query': query})

def profile(request):
    return render(request, 'profile.html')

def about(request):
    return render(request, 'about.html')

def station_dashboard(request):
    stations = ChargingStation.objects.all()
    return render(request, 'station_dashboard.html', {'stations': stations})

def search_location(request):
    if request.method == 'GET':
        query = request.GET.get('query', '')
        stations = ChargingStation.objects.filter(Q(name__icontains=query) | Q(location__icontains=query)) if query else ChargingStation.objects.all()
        stations_data = [{
            "id": station.id,
            "name": station.name,
            "location": station.location,
            "latitude": station.latitude,
            "longitude": station.longitude,
            "status": station.status
        } for station in stations]
        return JsonResponse({"stations": stations_data}, safe=False)
    return JsonResponse({"error": "Invalid request"}, status=400)

def map_view(request):
    stations = ChargeStation.objects.all()
    return render(request, 'map.html', {'stations': stations})
def logout(request):
    logout(request)
    return redirect('login')