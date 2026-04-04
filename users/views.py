from .models import *
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .custemers import Send_to_Customer


def Home_Page(request):

    if request.method == "POST":
        fullname = request.POST["fullname"]
        email = request.POST["email"]
        message = request.POST["message"]
        contact_form = FeedBack(fullname=fullname, email=email, message=message)
        contact_form.save()
        Send_to_Customer(email)
        messages.success(request ,"Thank You For Your Feedback Please Check your Email.")
        return redirect('home')

    about = About_Me.objects.all()
    profile = Profile.objects.all()
    social = Social_Media.objects.all()
    portfolio = Portfolio.objects.all()
    projects = Project.objects.all()
    for i in projects:
        print(i)
    feedback = FeedBack.objects.filter(is_private=False)
    context = {"about":about, "profile":profile, "social":social, "portfolio":portfolio, "projects":projects, "feedback":feedback}
    return render(request, "index.html", context)


@login_required(login_url="home")
def Admin_Page(request):
    Feedback = FeedBack.objects.all()
    return render(request, "admin.html", {"Feedback":Feedback})


def toggle_privacy(request, feedback_id):
    feedback = get_object_or_404(FeedBack, id=feedback_id)
    feedback.is_private = not feedback.is_private
    feedback.save()
    messages.success(request, "successfully Chenged")
    return redirect("admin")