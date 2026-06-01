from django.shortcuts import render, redirect
from .models import Blog

def home(request):
    if request.method == "POST":
        title = request.POST["title"]
        content = request.POST["content"]
        author = request.POST["author"]

        Blog.objects.create(
            title=title,
            content=content,
            author=author
        )

        return redirect("/")

    blogs = Blog.objects.all()

    context = {
        "blogs": blogs
    }

    return render(request, "home.html", context)

def detail_blog(request, id):
    blog = Blog.objects.get(id=id)

    context = {
        "blog": blog
    }

    return render(request, "detail.html", context)

def update_blog(request, id):
    blog = Blog.objects.get(id=id)

    if request.method == "POST":
        blog.title = request.POST["title"]
        blog.content = request.POST["content"]
        blog.author = request.POST["author"]

        blog.save()

        return redirect("/")

    context = {
        "blog": blog
    }

    return render(request, "update.html", context)

def delete_blog(request, id):
    blog = Blog.objects.get(id=id)
    blog.delete()

    return redirect("/")
