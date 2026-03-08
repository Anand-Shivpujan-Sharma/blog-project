from django.shortcuts import render
from blog.models import Category,Blog


def home(request):
    #categories = Category.objects.all()
    featured_posts = Blog.objects.filter(is_featured=True,status = 'Published').order_by('updated_at')
    short_description = Blog.objects.all()
    posts = Blog.objects.filter(is_featured=False, status='Published')
    #print(featured_posts)
    print(type(posts))
    context ={
        #'categories':categories,
        'featured_posts':featured_posts,
        'short_description':short_description,
        'posts':posts


    }
    return render(request, 'home.html',context)