from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse_lazy

from AccountApp.models import Specialty

from django.http import Http404
from django.views.generic import ListView, CreateView
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello, {name}! You're at the AccountApp index.")


#def listSpecialities(request):
   # list=Specialty.objects.all()
   # return render(request, 'accounts/liste.html', {'specialities': list})

class ListSpecialitiesView(ListView):
    model = Specialty
    template_name = 'accounts/liste.html'
    context_object_name = 'specialities'


class AddSpecialityView(CreateView):
    model = Specialty
    template_name = 'accounts/form.html'
    fields = '__all__'
    success_url = reverse_lazy('listSpecialities')

def detailSpeciality(req,id):
    try:
        speciality = Specialty.objects.get(pk=id)
        liste_doc=speciality.doctors.all()
    except Specialty.DoesNotExist:
        return Http404("Speciality not found.", status=404)
    return render(req, 'accounts/detail_speciality.html',
                   {'spec': speciality, 'doctors': liste_doc})