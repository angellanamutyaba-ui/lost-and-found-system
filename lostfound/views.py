from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .forms import RegisterForm, ItemForm
from .models import Item
from django.contrib.auth.decorators import login_required


def home(request):
    items = Item.objects.all()
    return render(request, 'lostfound/home.html', {'items': items})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'lostfound/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'lostfound/login.html', {'error': 'Invalid credentials'})

    return render(request, 'lostfound/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
def add_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.reporter = request.user
            item.save()
            return redirect('home')
    else:
        form = ItemForm()

    return render(request, 'lostfound/add_item.html', {'form': form})
from django.shortcuts import render
from .models import Item

def items(request):
    query = request.GET.get('q')
    status = request.GET.get('status')

    items = Item.objects.all().order_by('-date_posted')

    # SEARCH
    if query:
        items = items.filter(name__icontains=query)

    # FILTER
    if status:
        items = items.filter(status=status)

    context = {
        'items': items,
        'query': query,
        'status': status,
    }

    return render(request, 'lostfound/items.html', context)