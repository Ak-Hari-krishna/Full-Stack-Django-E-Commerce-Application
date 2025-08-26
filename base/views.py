from django.shortcuts import render,redirect
from .models import Products,CartModel
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    all_products=Products.objects.all()
    show_categories=True


    #trending functionality
    if 'trending' in request.GET:
        trending_data=Products.objects.filter(trending=1)
        all_products=trending_data
        show_categories=False

    if 'offer' in request.GET:
        offer_data=Products.objects.filter(offer=1)
        all_products=offer_data
        show_categories=False

    
    #category search
    product_categories=[]
    for i in all_products:
        if i.category not in product_categories:
            product_categories+=[i.category]

    if 'category_query' in request.GET:
        category_query_data=request.GET['category_query']
        print(category_query_data)
        all_products=Products.objects.filter(category=category_query_data)
        print(all_products)
        context={'all_products':all_products,'products_categories':product_categories}
        return render(request,'home.html',context)
    
    # if request.method=='POST':
    #     category_data=request.POST['category']
    #     name_data=request.POST['name']
    #     desc_data=request.POST['desc']
    #     price_data=request.POST['price']
    #     img_data=request.FILES['img']
    #     Products.objects.create(category=category_data,name=name_data,desc=desc_data,price=price_data,image=img_data)
    #     return redirect('home')

    #search functionality
    if 'q' in request.GET:
        q=request.GET['q']
        #print(query_data)
        category_nav=False
        all_data=Products.objects.filter(Q(category__icontains=q) | Q(name__icontains=q))
        all_products=all_data

    context={'all_products':all_products,'product_categories':product_categories,'show_categories':show_categories}
    return render(request,'home.html',context)

def details(request,id):
    a=Products.objects.get(id=id)
    return render(request,'details.html',{'data':a})


@login_required(login_url='login_')
def cart(request):
    cart_products=CartModel.objects.filter(host=request.user)
    print(cart_products)
    cart_products_count=CartModel.objects.filter(host=request.user)
    context={'cart_products':cart_products,'cart_products_count':cart_products_count}
    return render(request,'cart.html',context)

#ADD TO CART

@login_required(login_url='login_')
def addtocart(request,id):
    product=Products.objects.get(id=id)

    try:
        item_exist=CartModel.objects.get(name=product.name)
        item_exist.quantity+=1
        item_exist.totalprice+=item_exist.price
        item_exist.save()

    except:
        CartModel.objects.create(category=product.category,name=product.name,desc=product.desc,price=product.price,host=request.user)

    return redirect('cart')



def login_(request):
    login_nav=True

    if request.method=='POST':
        uname_data=request.POST['username']
        pw_data=request.POST['password']
        u=authenticate(username=uname_data,password=pw_data)
        if u is not None:
            login(request,u)
            if request.user.is_authenticated:
                return redirect('home')
            
    
            
    return render(request,'login_.html',{'login_nav':login_nav})


@login_required(login_url='login_')
def logout_(request):
    logout(request)
    return redirect('login_')


def register_(request):
    login_nav=True
    if request.method == 'POST':
        fname_data=request.POST['firstname']
        uname_data=request.POST['username']
        email_data=request.POST['email']
        pw_data=request.POST['password']
        u=User.objects.create(first_name=fname_data,username=uname_data,email=email_data)
        u.set_password(pw_data)
        u.save()
        return redirect('login_')

    return render(request,'register.html',{'login_nav':login_nav})
