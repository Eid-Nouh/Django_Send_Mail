
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
# Email
from django.core.mail import send_mail 
from django.conf import settings



def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # التحقق لو المستخدم موجود
        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already exists"})

        # إنشاء المستخدم
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # Email
        # إرسال رسالة ترحيب
        send_mail(
            subject="Welcome 🎉",
            message=f"Hello {username}, welcome to our website!",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )

        return redirect("success")

    return render(request, "register.html")




def success(request):
    return render(request, "success.html")