from django.db import models
from django.contrib.auth.models import User

class About_Me(models.Model):
    about = models.TextField()

    def __str__(self) -> str:
        return self.about


class Profile(models.Model):
    Profile_Pic = models.ImageField(upload_to="profile")
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    Birthday = models.DateField()
    Address1 = models.TextField()
    Address2 = models.TextField(blank=True, null=True, default="Ethiopia")
    phone = models.CharField(max_length=9)

    def __str__(self) -> str:
        return self.phone

class Portfolio(models.Model):
    CATEGORY = (
        ("applications", "App"),
        ("web", "Web"),
        ("certificate", "Certificate")
    )
    image = models.ImageField(upload_to="portfolios/")
    title = models.CharField(max_length=50)
    category = models.CharField(choices=CATEGORY)

    distribution = models.TextField(blank=True, null=True)
    date = models.DateField(auto_now_add=True)
    source_code = models.SlugField(blank=True, null=True)
    live = models.SlugField(blank=True, null=True)

    def __str__(self):
        return self.category

class Social_Media(models.Model):
    name = models.CharField(max_length=20, blank=True, null=True)
    link = models.TextField(blank=True, null=True)

    def __str__(self) -> str:
        return self.link

class Client(models.Model):
    Client_Logo = models.ImageField(upload_to="client")
    Client_Name = models.CharField(max_length=50)

    def __str__(self) -> str:
        return self.Client_Name
    
class FeedBack(models.Model):
    fullname = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    message = models.TextField(max_length=500)
    is_private = models.BooleanField(default=True)
    create_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.fullname