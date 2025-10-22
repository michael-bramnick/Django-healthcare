from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View

from hospital.models import Doctor
from .models import Appointment

class AppointmentView(View):
    def get(self, request, *args, **kwargs):
        context = {
            'doctors': Doctor.objects.all()
        }
        return render(request, 'appointment/appointments.html',context)

    def post(self, request, *args, **kwargs):
        # Personal data collection removed for privacy
        # name = request.POST.get('name')
        # phone = request.POST.get('phone')
        # email = request.POST.get('email')
        date = request.POST.get('date')
        time = request.POST.get('time')
        extra_note = request.POST.get('message')
        doctor_id = request.POST.get('doctor')

        if doctor_id:
            doctor = get_object_or_404(Doctor, id=doctor_id)

        if doctor and date and time and extra_note:
            # Generate unique appointment ID
            import uuid
            appointment_id = f'APT-{str(uuid.uuid4())[:8].upper()}'
            Appointment.objects.create(appointment_id=appointment_id, doctors=doctor, extra_note=extra_note, time=time, date=date)
            messages.success(request,'Appointment booked successfully')
        return redirect('appointment')


