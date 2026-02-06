from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
from django.contrib.auth import logout as auth_logout
from django.shortcuts import render, redirect
from django.contrib import messages
from.models import item,details,categories,Cart,payment
from django.shortcuts import get_object_or_404
def index(request):
    category=categories.objects.all()
    items=item.objects.all()
    specials=item.objects.filter(special=True)
    # views.py
    for s in specials:
        if s.discount:  # make sure discount exists
            s.final_price = s.item_price * (1 - s.discount / 100)
        else:
            s.final_price = s.item_price

    if'email' in request.session:
        current_user=request.session['email']
        return render (request,'index.html',{'item':items,'current_user':current_user,'category':category,'specials':specials})
                
   
    return render(request,'index.html',{'item':items,'category':category,'specials':specials} )
def register(request):
    if request.method == 'POST':
         #views objects name=html page given name(name=name)
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if details.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
        else:                     #models object name=views object name
            details.objects.create(name=name, email=email, password=password)
            return redirect('login')

    return render(request,'register.html')
def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = details.objects.get(email=email, password=password)
            request.session['email'] = user.email
            return redirect('index')
        except details.DoesNotExist:
            messages.error(request, 'Invalid email or password')

    return render(request, 'login.html')

def about(request):

    
    if'email' in request.session:
        current_user=request.session['email']
        return render (request,'about.html',{'current_user':current_user})
    return render(request,'about.html')
def logout(request):
        
    auth_logout(request)
    request.session.flush()
    return redirect('index')
def book(request):
    return render(request,'book.html')
def book_table(request):
   
    if'email' in request.session:
        current_user=request.session['email']
        return render (request,'book_table.html',{'current_user':current_user})
    return render(request,'book_table.html')

def add_to_cart(request, item_id):
    if 'email' not in request.session:
        return redirect('login')  # or wherever your login page is

    current_user = details.objects.get(email=request.session['email'])
    selected_item = get_object_or_404(item, id=item_id)

    cart_item, created = Cart.objects.get_or_create(
        user=current_user,
        item=selected_item
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('view_cart')


def view_cart(request):
    if 'email' not in request.session:
        return redirect('login')

    current_user = details.objects.get(email=request.session['email'])
    cart_items = Cart.objects.filter(user=current_user)

    total = sum([c.total_price() for c in cart_items])
    specials=item.objects.filter(special=True)
    for s in specials:
        if s.discount:  # make sure discount exists
            s.final_price = s.item_price * (1 - s.discount / 100)
        else:
            s.final_price = s.item_price

    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total,'specials':specials})


def remove_from_cart(request, item_id):

    cart_item = get_object_or_404(Cart, id=item_id)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()  # Optional: remove item if quantity goes to 0

    return redirect('view_cart')


def add_cart(request,item_id):
    cart_item = get_object_or_404(Cart, id=item_id)

    cart_item.quantity += 1
    cart_item.save()

    return redirect('view_cart')
def payments(request):
    current_user = details.objects.get(email=request.session['email'])

    cart_items = Cart.objects.filter(user=current_user)
    items=cart_items.count()
    total = sum([c.total_price() for c in cart_items])
    return render(request, 'payment.html', {
        'current_user': current_user,
        'item_quantity':items,
        'total_price': total
    })




def debit(request):
    current_user = details.objects.get(email=request.session['email'])
    cart_items = Cart.objects.filter(user=current_user)
    total = sum([c.total_price() for c in cart_items])
    if request.method=='POST':
        name=request.POST.get('user_name')
        debit_numbers=request.POST.get('debit_number')
        expiry_dates=request.POST.get('expiry_date')
        ccv_numbers=request.POST.get('ccv_number')

        payment.objects.create(user_name=name,debit_number=debit_numbers,expiry_date=expiry_dates,ccv_number=ccv_numbers)

        return HttpResponse("<h1>Payment Success </h1>")
    return render(request, 'debit.html', {'total': total})
from django.shortcuts import render, redirect
from .models import details, Cart

def credit_card(request):
    # Get current user from session
    current_user = details.objects.get(email=request.session['email'])
    
    # Get cart items for user
    cart_items = Cart.objects.filter(user=current_user)
    
    # Calculate total
    total = sum([c.total_price() for c in cart_items])
    
    if request.method == 'POST':
        credit_number = request.POST.get('credit_number')
        date = request.POST.get('date')
        ccv = request.POST.get('ccv')
        payment.objects.create(card_number=credit_number,expiry_date=date,ccv_number=ccv)
        # Here you would normally validate and process payment
        # For now, just redirect to a success page
        return HttpResponse('payment_success')  # <-- change this to your success URL
    
    return render(request, 'credit_cart.html', {'total': total})


def upi(request):
    current_user=details.objects.get(email=request.session['email'])
    cart_items=Cart.objects.filter(user=current_user)
    total=sum([c.total_price()for c in cart_items])
    return render(request,'upi.html',{'total':total})