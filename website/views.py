from django.shortcuts import render,redirect
from website.models import *

# Create your views here.
def index(request):
    return render(request, 'index.html') 

def product(request):
    return render(request, 'products.html') 

def services(request):
    return render(request, 'services.html') 

def about(request):
    return render(request, 'about.html') 

def careers(request):
    cobj=jobs.objects.all()
    print(cobj)
    return render(request, 'carrers.html',{"cobj":cobj}) 

def downloads(request):
    return render(request, 'downloads.html') 

def contact(request):
    return render(request, 'contact.html') 

def savenewsletter(request):
    nemail=request.POST.get("nemail")
    nw=newsletter()
    nw.emailid=nemail
    nw.save()
    messages.success(request, 'Successfully Subscribed')
    return redirect('/')

def savesform(request):
    fname=request.POST.get("fname")
    femail=request.POST.get("femail")
    fsubject=request.POST.get("fsubject")
    fmessage=request.POST.get("fmessage")
    ff=feedbackform()
    ff.name=fname
    ff.emailid=femail
    ff.subject=fsubject
    ff.message=fmessage
    ff.save()
    messages.success(request, 'Successfully Subscribed')
    return redirect('/')



def savejob(request):
    fid = request.POST.get("fid")
    jfname = request.POST.get("jfname")
    jlname = request.POST.get("jlname")
    jloca = request.POST.get("jloca")
    jcontact = request.POST.get("jcontact")
    jresume = request.FILES.get("jresume")
    jattc = request.FILES.get("jattc")
    jemail = request.POST.get("jemail")
    jsd = request.POST.get("jsd")

    # Check if fid is provided
    if not fid:
        messages.error(request, "Job ID is missing.")
        return redirect('/careers')

    try:
        job = jobs.objects.get(id=fid)
    except jobs.DoesNotExist:
        messages.error(request, "The selected job does not exist.")
        return redirect('/careers')  # or return a 404 page

    ff = applications()
    ff.apjid = job
    ff.fname = jfname
    ff.lname = jlname
    ff.email = jemail
    ff.location = jloca
    ff.contact = jcontact
    ff.attachment = jresume
    if jattc:
        ff.otherattachment = jattc
    ff.shortdesc = jsd
    ff.save()

    messages.success(request, 'Application submitted successfully.')
    return redirect('/')


def jobapp(request,id): 
    jb=jobs.objects.get(id=id)
    return render(request, 'jobapp.html',{"jb":jb}) 