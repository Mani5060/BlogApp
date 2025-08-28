from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.models import User
from BlogApp.models import Post,content
from django.contrib.auth import authenticate,login,logout
from django.core.mail import send_mail
# Create your views here.

def form_content(request):
    if request.method=='GET':
        return render(request,'Post.html')
    else:
        title=request.POST['title']
        body=request.POST['content']
    print(title)
    print(body)

    context={}
    c=content.objects.create(title=title,content=body)
    c.save()
    return HttpResponse("Data Fetched Successfully")

def dashboard(request):
    user = request.user
    posts = Post.objects.filter(author=user)
    return render(request, 'dashboard.html', {'data': posts}) 

    m=content.objects.all()
    d={}
    d['data']=m
    return render(request,'dashboard.html',d)

def mdelete(request,mid):
    m=content.objects.filter(id=mid)
    m.delete()
    return redirect('/dashboard')

def medit(request,mid):
    if request.method=='GET':
        m=content.objects.filter(id=mid)
        d={}
        d['data']=m
        return render(request,'edit.html',d)
    else:
        title=request.POST['title']
        body=request.POST['content']

        m=content.objects.filter(id=mid)
        m.update(title=title,content=body)
        return redirect('/dashboard')


def User_register(request):
    if request.method=='GET':
        return render(request,'register.html')
    else:
        name=request.POST['uname']
        email=request.POST['uemail']
        p=request.POST['upass']
        cp=request.POST['ucpass']

    context={}
    if name=="" or email=="" or p=="" or cp=="":
            #print("Allfields are mandetory...!!!")
            context['errmsg']="All fields are mandetory...!!!"
            return render(request,'register.html',context)
        
    elif len(p)<8:
            #print("Password should be more than 8 character")
            context['errmsg']="Password should be more than 8 character"
            return render(request,'register.html',context)
    elif p!=cp:
            #print("password & confirm password must be same")
            context['errmsg']="password & confirm password must be same"
            return render(request,'register.html',context)
            
    else:
            try:
               u=User.objects.create(username=name,email=email)
               u.set_password(p)
               u.save()
               return redirect('/login')
            except Exception:
               context['errmsg']="User Already Exist"
               return render(request,'register.html',context)
               

def user_login(request):
    if request.method=='GET':
        return render(request,'login.html')
    else:
        name=request.POST['uname']
        p=request.POST['upass']
        #print(name)
        #print(p)

        u=authenticate(username=name,password=p)
        #print(u)
        #if u!=None:
        if u is not None:
            #print('Login Successfull')
            login(request,u)
            #return HttpResponse('Login Successfull....')
            return redirect('/price')
        else:
            #print('Invalid Credential')
            context={}
            context['errmsg']='Invalid Credential'
            return render(request,'login.html',context)
        
def user_logout(request):
     logout (request)
     return redirect('/price')

def price(request):
    return render(request,'price.html')


def pay(request):
     return render(request,'pay.html')


def paymentsuccess(request):
    sub='Payment successfull'
    frm='manmeetsinghghurra@gmail.com'
    msg='Thanks Your Payment Has been Done Successfully'


    u=User.objects.filter(id=request.user.id)
    to=u[0].email

    send_mail(
        sub,
        msg,
        frm,
        [to],
        fail_silently=False
    )




    return render(request,'paymentsuccess.html')