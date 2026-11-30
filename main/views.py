from django.shortcuts import render
from .models import Testimony

# Create your views here.

def home(request):
    testimonials = Testimony.objects.all()

    context ={
        "testimonials": testimonials
    }
  



def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def blog(request):
    return render(request, 'blog.html')

def cases(request):
    return render(request, 'cases.html')

def main(request):
    return render(request, 'main.html')

def services(request):
    return render(request, 'services.html')

def blogsingle(request):
    return render(request, 'blog-single.html')

def market(request):
    return render(request, 'marketAnalysis.html')

def general(request):
    return render(request, 'generalConsultancy.html')

def advisory(request):
    return render(request, 'accountingAdvisor.html')

def structure(request):
    return render(request, 'structuredAssestment.html')

def terms(request):
    return render(request, 'terms.html')

def policy(request):
    return render(request, 'policies.html')
