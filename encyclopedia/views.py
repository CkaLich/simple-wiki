from django.shortcuts import render
from markdown2 import Markdown
import random

from . import util

def convertMdToHtml(title):
    text = util.get_entry(title)
    markdowner = Markdown()
    if text == None:
        return None
    else:
        return markdowner.convert(text)


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):
    title = title.title()
    content = convertMdToHtml(title)
    if content == None:
        return render(request, "encyclopedia/error.html", {
            "message": "This page does not exist!"
        })
    else:
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": content
        })


def search(request):
    if request.method == "POST":
        page = request.POST['q'].title()
        content = convertMdToHtml(page)
        matches = []
        nothing = "Page not exist!"
        if content is not None:
            return render(request, "encyclopedia/entry.html", {
            "title": page,
            "content": content
        })
        else:
            pages = util.list_entries()
            for giraffe in pages:
                if page.lower() in giraffe.lower():
                    matches.append(giraffe)
            return render(request, "encyclopedia/search.html", {
                "matches": matches
            })


def new_page(request):
    if request.method == "GET":
        return render(request, "encyclopedia/new_page.html")
    else:
        title = request.POST['title'].title()
        content = request.POST['content']
        isTitle = util.get_entry(title)
        if isTitle is not None:
            return render(request, "encyclopedia/error.html", {
                "message": "This page is already exists!"
            })
        else:
            util.save_entry(title, content)
            html_content = convertMdToHtml(content)
            return render(request, "encyclopedia/entry.html", {
                "title": title,
                "content": html_content
            })

def edit(request):
    if request.method == "POST":
        title = request.POST['entry_title']
        content = util.get_entry(title)
        return render(request, "encyclopedia/edit.html", {
            "title": title,
            "content": content
        })

def save_edit(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        util.save_entry(title, content)
        html_content = convertMdToHtml(title)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": html_content
        })

def randm(request):
    title = random.choice(util.list_entries())
    content = convertMdToHtml(title)
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": content
    })
