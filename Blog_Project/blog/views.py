from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from.models import Blog
from django.contrib.auth import  authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def home(request):
    blogs=Blog.objects.all().order_by('-created_at')
    return render(request,'home.html',{'blogs':blogs})
    
def about(request):
    return render(request,'about.html')

@login_required
def add_blog(request):
    if request.method=="POST":
        data=request.POST
        title=data.get('title')
        content=data.get('content')
        slug=data.get('slug')
        image=request.FILES.get('image')
        
        Blog.objects.create(
            user=request.user,
            title=title,
            content=content,
            slug=slug,
            image=image,
        )
        return redirect('home')
    return render(request,'add_blog.html')
def register(request):
    if request.method=="POST":
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        
        if password != confirm_password:
            messages.info(request, 'Passwords do not match')
            return redirect('register')

        user=User.objects.filter(username=username)
        if user.exists():
            messages.info(request,'User already taken')
            return redirect('register')
        user=User.objects.create_user(
            username=username,
            email=email,
            
        )
        user.set_password(password)
        user.save()
        messages.info(request,'Account created successfully')
        return redirect('login')
        
    return render(request,'register.html')
def login_view(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        
        if not User.objects.filter(username=username).exists():
            messages.info(request,'Invalid Username')
            return redirect('login')
        user=authenticate(username=username,password=password)
        if user is None:
              messages.info(request,'Invalid Password')
              return redirect('login')
        else:
            login(request,user)
            return redirect ('home')
            
    return render(request,'login.html')

def blog_detail(request,slug):
    blog=Blog.objects.get(slug=slug)
    return render(request,'blog_detail.html',{'blog':blog})
@login_required
def delete_blog(request,id):
    blog=Blog.objects.get(id=id)
    if blog.user!=request.user:
        return redirect('home')
    blog.delete()
    return redirect('home')
@login_required
def update_blog(request,id):
    blog=Blog.objects.get(id=id)
    if blog.user != request.user:
        return redirect('home')
    if request.method=="POST":
        data=request.POST 
        title=data.get('title')
        content=data.get('content')
        slug=data.get('slug')
        if request.FILES.get('image'):
            blog.image = request.FILES.get('image')

        
        blog.title=title
        blog.content=content
        blog.slug=slug
      
      

        blog.save()
        return redirect('blog_detail', blog.slug)
    return render(request,'edit_blog.html',{'blog':blog})
        
        

    

def logout_page(request):
    logout(request)
    return redirect ('login')


