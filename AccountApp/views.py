from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.urls import reverse, reverse_lazy

from AccountApp.models import Specialty, Patient
from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm


from django.http import Http404
from django.views.generic import DeleteView, ListView, CreateView, UpdateView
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


class ListPatientsView(ListView):
    model = Patient
    template_name = 'accounts/liste_patients.html'
    context_object_name = 'patients'

class MesRdvs(ListView):
    model = Appointment
    template_name = 'accounts/RendezVousByPatient.html'
    context_object_name = 'listerendezvous'
    def get_queryset(self):
        self.patient=get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return (Appointment.objects.filter(patient=self.patient).select_related('doctor'))
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class updateRdvView(UpdateView):
    model = Appointment
    #fields = ['appointment_date', 'reason']
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listerendezvousByPatient', args=[self.object.patient_id])  

class DeleteAppointment(DeleteView):
    model=Appointment
    template_name='accounts/confirm_rdv.html'
    def get_success_url(self):
        return reverse('listerendezvousByPatient', args=[self.object.patient_id])