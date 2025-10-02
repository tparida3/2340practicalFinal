from django.shortcuts import render, get_object_or_404
from .forms import PetitionForm
from .models import Petition
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required



# Create your views here.

def petition_page(request):
    petitions = Petition.objects.all()
    return render(request, "petitions/petition_page.html", {"petitions": petitions})

@login_required
def add_petition(request):
    if request.method == "POST":
        form = PetitionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("petition_page")
    else:
        form = PetitionForm()
    return render(request, "petitions/add_petition.html", {"form": form})

@login_required
def vote_petition(request, petition_id):
    petition = get_object_or_404(Petition, id = petition_id)
    if request.user not in petition.voters.all():
        petition.voters.add(request.user)
        #petition.voters_count+=1
    return redirect('petition_page')

