from django.contrib import messages
from django.shortcuts import render,redirect
from django.views.decorators.http import require_POST
from .models import Profile,Project,Skill,Experience,Certification,ContactMessage
def home(request):
    return render(request,"portfolio/home.html",{"profile":Profile.objects.first(),"projects":Project.objects.filter(published=True),"skills":Skill.objects.all(),"experiences":Experience.objects.all(),"certifications":Certification.objects.all()})
@require_POST
def contact(request):
    name=request.POST.get("name","").strip(); email=request.POST.get("email","").strip(); message=request.POST.get("message","").strip()
    if name and email and message:
        ContactMessage.objects.create(name=name,email=email,subject=request.POST.get("subject",""),message=message)
        messages.success(request,"Thank you. Your message has been received.")
    else: messages.error(request,"Please complete the required fields.")
    return redirect("portfolio:home")
