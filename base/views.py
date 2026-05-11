from django.shortcuts import render,redirect
from .models import CartModel, Product
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.



def home(request):
    if request.user.is_authenticated:
        cartproductscount = CartModel.objects.filter(host=request.user).count()
    else:
        cartproductscount = False

    nomatch = False
    offer = False
    trending = False

    if 'q' in request.GET:
        q = request.GET['q']
        all_products = Product.objects.filter(Q(pname__icontains = q)|Q(pdesc__icontains = q))
        # print(len(all_products))#1
        if len(all_products)==0:
            nomatch = True
    elif 'cat' in request.GET:
        cat = request.GET['cat']
        all_products = Product.objects.filter(pcategory = cat)
    elif 'trending' in request.GET:
        all_products = Product.objects.filter(trending = True)
        trending = True
    elif 'offer' in request.GET:
        all_products = Product.objects.filter(offer = True)
        offer = True
    else:
        all_products = Product.objects.all()

    category = []
    for i in Product.objects.all():
        if i.pcategory not in category:
            category+=[i.pcategory]
    return render(request,'home.html',{'all_products':all_products,'nomatch':nomatch,'category':category,'trending':trending,'offer':offer,'cartproductscount':cartproductscount})


@login_required(login_url='login_')
def add_to_cart(request,pk):
    product = Product.objects.get(id=pk) #get  
    cp = CartModel.objects.filter(pname = product.pname,host=request.user).first()
    if cp:
        cp.quantity+=1
        cp.total_price+=product.price
        cp.save()
    else:
        CartModel.objects.create(
            pname = product.pname,
            price = product.price,
            pcategory = product.pcategory,
            quantity = 1,
            total_price = product.price,
            host = request.user
        )
    return redirect('home')


@login_required(login_url='login_')
def cart(request):
    cartproductscount = CartModel.objects.filter(host=request.user).count()
    cartproduct = CartModel.objects.filter(host=request.user)
    # print(cartproduct)
    TA=0
    for i in cartproduct:
        TA+=i.total_price
    return render(request,'cart.html',{'cartproduct':cartproduct,'TA':TA,'cartproductscount':cartproductscount,'profile_nav':True})


@login_required(login_url='login_')
def remove(request,pk):
    CartModel.objects.get(id=pk).delete()
    return redirect('cart')


def sum(request,pk):
    data = CartModel.objects.get(id=pk)
    data.quantity+=1
    data.total_price+=data.price
    data.save()
    return redirect('cart')


def min(request,pk):
    data = CartModel.objects.get(id=pk)
    data.quantity-=1
    data.total_price-=data.price
    data.save()
    return redirect('cart')

def knowus(request):
    return render(request,'knowus.html')

def supportus(request):
    return render(request,'supportus.html')