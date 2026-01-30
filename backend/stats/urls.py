from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_all_statistics, name='all-statistics'),
    path('overview/', views.get_overview, name='overview'),
    path('lifecycle/', views.get_lifecycle, name='lifecycle'),
    path('departments/', views.get_departments, name='departments'),
    path('authorities/', views.get_authorities, name='authorities'),
    path('categories/', views.get_categories, name='categories'),
    path('values/', views.get_values, name='values'),
    path('tenders/', views.get_all_statistics, name='tenders'),
    path('raw/', views.get_raw_tender_data, name='raw-tender-data'),
]