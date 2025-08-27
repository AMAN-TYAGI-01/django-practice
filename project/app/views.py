from django.shortcuts import render
from .models import Practice

# Create your views here.

def home(request):
    return render(request,'home.html')


def about(request,pk):
    data1=Practice.objects.get(id=pk)
    data2={
                    "id":data1.id,
                    "name":data1.Pra_name,
                    "email":data1.Pra_email,
                    "image":data1.Pra_image,
                    "resume":data1.Pra_resume,
                    "password":data1.Pra_password,
                }
    return render(request,'about.html',{'data2':data2})


def dashboard(request,pk):
    data1=Practice.objects.get(id=pk)
    data2={
                    "id":data1.id,
                    "name":data1.Pra_name,
                    "email":data1.Pra_email,
                    "image":data1.Pra_image,
                    "resume":data1.Pra_resume,
                    "password":data1.Pra_password,
                }
    return render(request,'dashboard.html',{'data2':data2})

def registration(request):
    print(request.method)
    print(request.POST)
    print(request.FILES)
    if request.method=="POST":
        n=request.POST.get('name')
        e=request.POST.get('email')
        i=request.FILES.get('image')
        r=request.FILES.get('resume')
        p=request.POST.get('password')
        cp=request.POST.get('cpassword')

        print(n,e,i,r,p,cp)

        data=Practice.objects.filter(Pra_email=e)
        if data:
            msg1='email is alredy exits'
            return render(request,'registration.html',{'key1':msg1})   

        else:
            if p==cp:
                Practice.objects.create(Pra_name=n,Pra_email=e,Pra_image=i,Pra_resume=r,Pra_password=p)
                msg2='registration done'
                return render(request,'login.html',{'key2':msg2})
            else:
                msg3='password and confirm password does not match'
                return render(request,'registration.html',{'key3':msg3}) 


    return render(request,'registration.html')

def login(request):
    if request.method=="POST":
        loginemail=request.POST.get('email')
        psw=request.POST.get('password')
        user=Practice.objects.filter(Pra_email=loginemail)
        if user:
            data1=Practice.objects.get(Pra_email=loginemail)
            psw1=data1.Pra_password
            if psw==psw1:
                msg4='WELCOME TO DASHBOARD !!'
                data2={
                    "id":data1.id,
                    "name":data1.Pra_name,
                    "email":data1.Pra_email,
                    "image":data1.Pra_image,
                    "resume":data1.Pra_resume,
                    "password":data1.Pra_password,
                }
                return render(request,'dashboard.html',{'key4':msg4,'data2':data2})
            else:
                msg5='password does not match'
                return render(request,'login.html',{'key5':msg5})
            
        else:
            msg6='email not registered'
            return render(request,'login.html',{'key6':msg6})    
    return render(request,'login.html')


def logout(request):
    return render(request,'home.html')    