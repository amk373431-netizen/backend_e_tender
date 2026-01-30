"""backend URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static
import os

def health_check(request):
    return JsonResponse({'message': 'Server is running!', 'status': 'OK'})

def root_view(request):
    return JsonResponse({
        'message': 'Backend server is running with Tender247 API integration',
        'api_endpoints': {
            'health': '/api/health/',
            'statistics': '/api/statistics/',
            'tenders': '/api/statistics/tenders/'
        },
        'status': 'OK'
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/health/', health_check, name='health-check'),
    path('api/statistics/', include('stats.urls')),
    path('', root_view, name='home'),
]

# Serve static files (React build)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
else:
    # For production, serve React app for any non-API routes
    pass

# Fallback for SPA routing - removed duplicate