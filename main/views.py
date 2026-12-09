from django.shortcuts import render
from .models import Testimony, Blog, Comment, Contact

# Create your views here.


  



def home(request):
    testimonials = Testimony.objects.all()
    blogs = Blog.objects.all()[:3]
    
    context ={
            "testimonials": testimonials,
            "blogs": blogs
        }
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')

def contact(request):

    if request.method == "POST":

        full_name =- request.POST.get('name')
        email =- request.POST.get('email')
        subject =- request.POST.get('subject')
        message =- request.POST.get('message')

        # save to database
        contact_message = Contact.objects.creat(
            full_name=full_name,
            email=email,
            subject=subject,
            message=message

        )


    return render(request, 'contact.html')

def blog(request):
    return render(request, 'blog.html')

def cases(request):
    return render(request, 'cases.html')

def main(request):
    return render(request, 'main.html')

def services(request):
    return render(request, 'services.html')

def blogsingle(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    comments = post.comments.order_by('-created_at')[:3]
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
