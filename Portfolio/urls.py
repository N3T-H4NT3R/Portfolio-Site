from django.contrib import admin
from django.urls import path
from users import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("", views.Home_Page, name="home"),
    path('admin/', views.Admin_Page, name="admin"),
    path('carlos/', admin.site.urls, name="carlos"),
    path('feedback/<int:feedback_id>/', views.toggle_privacy, name='toggle_privacy'),
]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
