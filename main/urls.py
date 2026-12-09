from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('blog/', views.blog, name='blog'),
    path('cases/', views.cases, name='cases'),
    path('main/', views.main, name='main'),
    path('services/', views.services, name='services'),
    path('blog/<int.pk>/', views.blogsingle, name='blogsingle'),

       path('structuredAssestment/', views.structure, name='structuredAssestment'),
       path('accountingAdvisor/', views.advisory, name='accountingAdvisor'),
       path('generalConsultancy/', views.general, name='generalConsultancy'),
       path('marketAnalysis/', views.market, name='marketAnalysis'),
          path('terms-and-condition/', views.terms, name='terms'),
             path('policies/', views.policy, name='policies'),

]

 