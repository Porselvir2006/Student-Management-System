from django.urls import path,include
from.import views

urlpatterns = [
    path('',views.index,name = 'index'),
    path('home',views.home,name = 'home'),
    path('about',views.about,name = 'about'),
    path('department',views.department,name = 'department'),
    path('placementcell',views.placementcell,name='placementcell'),
    path('search',views.search,name='search'),
    path('contact',views.contact,name = 'contact'),
    path('api/departments/',views.department_api, name='department_api'),
    path('api/departments/<int:pk>/',views.department_detail_api,name='department_detail_api'),
]