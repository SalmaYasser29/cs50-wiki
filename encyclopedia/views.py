# encyclopedia/views.py
from django.shortcuts import render, redirect
from django.urls import reverse
import markdown2
import random
from django.http import HttpResponseRedirect

from . import util

# Create your views here.
def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    md = util.get_entry(title)
    if md is None:
        return render(request, "encyclopedia/error.html", {
            "message": f"The page '{title}' was not found."
        })
    html = markdown2.markdown(md)
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": html
    })

def search(request):
    # Accept GET or POST (form method can be GET)
    query = request.GET.get("q", "") if request.method == "GET" else request.POST.get("q", "")
    query = (query or "").strip()
    if not query:
        return redirect("index")

    entries = util.list_entries()
    # exact match (case-insensitive)
    for e in entries:
        if e.lower() == query.lower():
            # redirect to canonical entry name
            return redirect("entry", title=e)

    # substring matches (case-insensitive)
    results = [e for e in entries if query.lower() in e.lower()]
    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": results,
        "all_entries": results,
    })

def new_page(request):
    if request.method == "POST":
        title = (request.POST.get("title") or "").strip()
        content = request.POST.get("content") or ""
        if not title:
            return render(request, "encyclopedia/error.html", {"message": "Title cannot be empty."})
        entries = util.list_entries()
        if any(e.lower() == title.lower() for e in entries):
            return render(request, "encyclopedia/error.html", {
                "message": f"An entry with the title '{title}' already exists."
            })
        util.save_entry(title, content)
        return redirect("entry", title=title)
    return render(request, "encyclopedia/new.html")

def edit_page(request, title):
    md = util.get_entry(title)
    if md is None:
        return render(request, "encyclopedia/error.html", {"message": "Entry not found."})
    if request.method == "POST":
        content = request.POST.get("content", "")
        util.save_entry(title, content)
        return redirect("entry", title=title)
    # GET: show form pre-populated
    return render(request, "encyclopedia/edit.html", {"title": title, "content": md})

def random_page(request):
    entries = util.list_entries()
    if not entries:
        return redirect("index")
    choice = random.choice(entries)
    return redirect("entry", title=choice)


def delete_page(request, title):
    if request.method == "POST":
        success = util.delete_entry(title)
        if success:
            return redirect("index")
        else:
            return render(request, "encyclopedia/error.html", {
                "message": f"Could not delete '{title}'."
            })
    else:
        # Confirm deletion first
        return render(request, "encyclopedia/delete.html", {
            "title": title
        })