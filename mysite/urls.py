from django.contrib import admin
from django.urls import path, include   # ✅ include added
from dashboard import views as dash_views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', dash_views.home, name='home'),
    path('about/', dash_views.about, name='about'),
    path('basics/', dash_views.basics, name='basics'),
    path('hasan/', dash_views.hasan, name='hasan'),   # 👈 new

    path('accounts/', include('useraccounts.urls')),  # /accounts/login/, /accounts/register/
    path('items/', include('items.urls')),            # /items/, /items/add/
]
