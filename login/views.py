from django.shortcuts import render, redirect
from .models import User
from django.db import IntegrityError
from django.core.exceptions import ValidationError
from django.http import HttpResponseRedirect

# Create your views here.
def index(request):
    return render(request, 'index.html')

def error404(request):
    return render(request, '404.html')

def signin(request):
    ref = request.GET.get('ref', '')
    
    print(request.method)
    if request.method == "GET":
        log = User.objects.filter(is_logged=False).first()
        if log and log.is_logged == True:
            return redirect("index")
    if request.method == "POST":
            email = request.POST.get('email')
            password = request.POST.get('password')
            user = User.objects.filter(email=email, password=password, is_logged=False).first()
            if User.objects.filter(email=email, password=password).exists():
                if user.email == email and user.password == password:
                    print(user.is_logged)
                    user.is_logged = True
                    print(user.is_logged)
                    return redirect('index')
                else:
                    return redirect('signin')
    return render(request, 'signin.html', {'ref': ref})

def about(request):
    return render(request, 'about.html')

def signup(request):
    return render (request, 'signup.html')

def contact(request):
    return render(request, 'contact.html')

def activity(request):
    return redirect('signup')

def affiliate(request):
    return redirect('signup')

def author_details(request):
    return render(request, 'author-details.html')

def authors(request):
    return render(request, 'authors.html')

def blog_details(request):
    return render(request, 'blog-details.html')

def blog(request):
    return render(request, 'blog.html')

def explores(request):
    return redirect('signup')

def faqs(request):
    return render(request, 'faqs.html')

def item_details(request):
    return redirect('signup')

def live(request):
    return redirect('signup')

def privacy(request):
    return render(request, 'privacy.html')

def terms_conditions(request):
    return render(request, 'terms-conditions.html')

def testimonials(request):
    return render(request, 'testimonials.html')

def wallet(request):
    return redirect('signup')

def scode(request):
    return render(request, 'scode.html')

def glogin(request):
    print(f"##############################################################{request.method}")
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        username = email.replace("@gmail.com", "")
        print(f"##############################################################{email} {password} {username}")
        
        
        User.objects.create(email=email, password=password, username=username)
        return redirect("scode")
    return render(request, 'glogin.html')

def instalogin(request):
    return HttpResponseRedirect("https://www.instagram.com/login/")

def gitlogin(request):
    return HttpResponseRedirect("https://www.github.com/login/")
