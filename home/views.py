from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from datetime import datetime
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from home.models import Contact, UploadedImage  # 👈 Import the new model

# OLD (Unchanged)
def index(request):
    return render(request, 'index.html')

def base(request):
    return render(request, 'base.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        message = request.POST.get("message")
        contact = Contact(name=name, email=email, mobile=mobile,
                          message=message, date=datetime.today())
        contact.save()
        return HttpResponse("<h2>✅ Message sent successfully!</h2>")
    return render(request, 'contact.html')

def game(request):
    return render(request, 'game.html')

def joke(request):
    return render(request, 'joke.html')

def story(request):
    return render(request, 'story.html')

def motivation(request):
    return render(request, 'motivation.html')

def telegram(request):
    return render(request, 'telegram.html')

def reasoning(request):
    return render(request, 'reasoning.html')

def donation(request):
    return render(request, 'donation.html')

# -----------------------------------------
# 🆕 NEW VIEWS for Image Upload & Sharing
# -----------------------------------------

@require_http_methods(["GET", "POST"])
def image_gallery(request):
    """
    - GET: Show images
    - POST: Upload image(s)
    """
    if request.method == "POST":
        files = request.FILES.getlist("images")
        if not files:
            messages.error(request, "❌ Please select at least one image.")
            return redirect("image_gallery")

        for file in files:
            UploadedImage.objects.create(image=file, title=file.name)

        messages.success(request, f"📸 {len(files)} image(s) uploaded successfully!")
        return redirect("image_gallery")

    images = UploadedImage.objects.all().order_by('-created_at')
    for img in images:
        img.full_url = request.build_absolute_uri(img.image.url)

    return render(request, "image_gallery.html", {"images": images})


@require_http_methods(["POST"])
def image_delete(request, pk):
    """Delete selected image both from DB & storage."""
    img = get_object_or_404(UploadedImage, pk=pk)
    img.image.delete(save=False)
    img.delete()
    messages.success(request, "🗑️ Image deleted successfully!")
    return redirect("image_gallery")
